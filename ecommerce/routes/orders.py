from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
import stripe
import os
from models.order import Order, OrderItem
from models.cart import CartItem

orders_bp = Blueprint('orders', __name__)

stripe.api_key = os.getenv('STRIPE_SECRET_KEY', 'sk_test_your_key_here')

@orders_bp.route('/', methods=['GET'])
@login_required
def get_user_orders():
    orders = Order.query.filter_by(user_id=current_user.id).all()
    
    return jsonify({
        'orders': [o.to_dict() for o in orders],
        'count': len(orders)
    }), 200

@orders_bp.route('/<int:order_id>', methods=['GET'])
@login_required
def get_order(order_id):
    order = Order.query.get_or_404(order_id)
    
    if order.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    return jsonify(order.to_dict()), 200

@orders_bp.route('/checkout', methods=['POST'])
@login_required
def checkout():
    data = request.get_json()
    
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    
    if not cart_items:
        return jsonify({'error': 'Cart is empty'}), 400
    
    if not data or not data.get('shipping_address'):
        return jsonify({'error': 'Shipping address required'}), 400
    
    # Calculate total
    total_amount = sum(item.get_subtotal() for item in cart_items)
    
    # Create order
    order = Order(
        user_id=current_user.id,
        total_amount=total_amount,
        shipping_address=data['shipping_address'],
        status='pending'
    )
    
    # Create order items from cart
    for cart_item in cart_items:
        order_item = OrderItem(
            product_id=cart_item.product_id,
            quantity=cart_item.quantity,
            price=cart_item.product.price
        )
        order.items.append(order_item)
    
    db.session.add(order)
    db.session.commit()
    
    # Clear cart
    for item in cart_items:
        db.session.delete(item)
    db.session.commit()
    
    return jsonify({
        'message': 'Order created',
        'order_id': order.id,
        'total_amount': total_amount
    }), 201

@orders_bp.route('/<int:order_id>/payment', methods=['POST'])
@login_required
def create_payment(order_id):
    order = Order.query.get_or_404(order_id)
    
    if order.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    
    if not data or not data.get('token'):
        return jsonify({'error': 'Payment token required'}), 400
    
    try:
        charge = stripe.Charge.create(
            amount=int(order.total_amount * 100),  # Stripe uses cents
            currency='usd',
            source=data['token'],
            description=f'Order {order.id} for {current_user.email}'
        )
        
        order.status = 'paid'
        order.payment_id = charge['id']
        db.session.commit()
        
        return jsonify({
            'message': 'Payment successful',
            'payment_id': charge['id'],
            'order_id': order.id
        }), 200
    
    except stripe.error.CardError as e:
        return jsonify({'error': 'Card declined'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500
