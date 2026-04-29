from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
from models.product import Product
from models.order import Order
from models.user import User

admin_bp = Blueprint('admin', __name__)

def is_admin():
    return current_user.is_authenticated and current_user.is_admin

@admin_bp.route('/products', methods=['POST'])
@login_required
def create_product():
    if not is_admin():
        return jsonify({'error': 'Admin access required'}), 403
    
    data = request.get_json()
    
    if not data or not data.get('name') or not data.get('price'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    product = Product(
        name=data['name'],
        description=data.get('description', ''),
        price=data['price'],
        stock=data.get('stock', 0),
        category=data.get('category', ''),
        image_url=data.get('image_url', '')
    )
    
    db.session.add(product)
    db.session.commit()
    
    return jsonify({
        'message': 'Product created',
        'product_id': product.id
    }), 201

@admin_bp.route('/products/<int:product_id>', methods=['PUT'])
@login_required
def update_product(product_id):
    if not is_admin():
        return jsonify({'error': 'Admin access required'}), 403
    
    product = Product.query.get_or_404(product_id)
    data = request.get_json()
    
    if data.get('name'):
        product.name = data['name']
    if data.get('description'):
        product.description = data['description']
    if data.get('price'):
        product.price = data['price']
    if data.get('stock') is not None:
        product.stock = data['stock']
    if data.get('category'):
        product.category = data['category']
    if data.get('image_url'):
        product.image_url = data['image_url']
    
    db.session.commit()
    
    return jsonify({'message': 'Product updated'}), 200

@admin_bp.route('/products/<int:product_id>', methods=['DELETE'])
@login_required
def delete_product(product_id):
    if not is_admin():
        return jsonify({'error': 'Admin access required'}), 403
    
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    
    return jsonify({'message': 'Product deleted'}), 200

@admin_bp.route('/orders', methods=['GET'])
@login_required
def get_all_orders():
    if not is_admin():
        return jsonify({'error': 'Admin access required'}), 403
    
    orders = Order.query.all()
    
    return jsonify({
        'orders': [o.to_dict() for o in orders],
        'count': len(orders)
    }), 200

@admin_bp.route('/orders/<int:order_id>/status', methods=['PUT'])
@login_required
def update_order_status(order_id):
    if not is_admin():
        return jsonify({'error': 'Admin access required'}), 403
    
    order = Order.query.get_or_404(order_id)
    data = request.get_json()
    
    if not data or not data.get('status'):
        return jsonify({'error': 'Status required'}), 400
    
    valid_statuses = ['pending', 'paid', 'shipped', 'delivered']
    if data['status'] not in valid_statuses:
        return jsonify({'error': 'Invalid status'}), 400
    
    order.status = data['status']
    db.session.commit()
    
    return jsonify({'message': 'Order status updated'}), 200

@admin_bp.route('/users', methods=['GET'])
@login_required
def get_all_users():
    if not is_admin():
        return jsonify({'error': 'Admin access required'}), 403
    
    users = User.query.all()
    
    return jsonify({
        'users': [
            {
                'id': u.id,
                'username': u.username,
                'email': u.email,
                'is_admin': u.is_admin,
                'created_at': u.created_at.isoformat()
            }
            for u in users
        ],
        'count': len(users)
    }), 200

@admin_bp.route('/stats', methods=['GET'])
@login_required
def get_stats():
    if not is_admin():
        return jsonify({'error': 'Admin access required'}), 403
    
    total_users = User.query.count()
    total_products = Product.query.count()
    total_orders = Order.query.count()
    total_revenue = sum(o.total_amount for o in Order.query.all())
    
    return jsonify({
        'total_users': total_users,
        'total_products': total_products,
        'total_orders': total_orders,
        'total_revenue': total_revenue
    }), 200
