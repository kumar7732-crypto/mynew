from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
from models.cart import CartItem
from models.product import Product

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/', methods=['GET'])
@login_required
def get_cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    
    total = sum(item.get_subtotal() for item in cart_items)
    
    return jsonify({
        'items': [
            {
                'id': item.id,
                'product_id': item.product_id,
                'product_name': item.product.name,
                'price': item.product.price,
                'quantity': item.quantity,
                'subtotal': item.get_subtotal()
            }
            for item in cart_items
        ],
        'total': total,
        'item_count': len(cart_items)
    }), 200

@cart_bp.route('/add', methods=['POST'])
@login_required
def add_to_cart():
    data = request.get_json()
    
    if not data or not data.get('product_id') or not data.get('quantity'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    product = Product.query.get_or_404(data['product_id'])
    quantity = data['quantity']
    
    if quantity <= 0 or quantity > product.stock:
        return jsonify({'error': 'Invalid quantity'}), 400
    
    # Check if product already in cart
    existing_item = CartItem.query.filter_by(
        user_id=current_user.id,
        product_id=data['product_id']
    ).first()
    
    if existing_item:
        existing_item.quantity += quantity
    else:
        cart_item = CartItem(
            user_id=current_user.id,
            product_id=data['product_id'],
            quantity=quantity
        )
        db.session.add(cart_item)
    
    db.session.commit()
    
    return jsonify({'message': 'Product added to cart'}), 201

@cart_bp.route('/<int:item_id>', methods=['PUT'])
@login_required
def update_cart_item(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    
    if cart_item.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    
    if not data or 'quantity' not in data:
        return jsonify({'error': 'Missing quantity'}), 400
    
    quantity = data['quantity']
    
    if quantity <= 0 or quantity > cart_item.product.stock:
        return jsonify({'error': 'Invalid quantity'}), 400
    
    cart_item.quantity = quantity
    db.session.commit()
    
    return jsonify({'message': 'Cart item updated'}), 200

@cart_bp.route('/<int:item_id>', methods=['DELETE'])
@login_required
def remove_from_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    
    if cart_item.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    db.session.delete(cart_item)
    db.session.commit()
    
    return jsonify({'message': 'Item removed from cart'}), 200

@cart_bp.route('/clear', methods=['DELETE'])
@login_required
def clear_cart():
    CartItem.query.filter_by(user_id=current_user.id).delete()
    db.session.commit()
    
    return jsonify({'message': 'Cart cleared'}), 200
