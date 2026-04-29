from flask import Blueprint, request, jsonify
from app import db
from models.product import Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/', methods=['GET'])
def get_products():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    category = request.args.get('category', None)
    
    query = Product.query
    
    if category:
        query = query.filter_by(category=category)
    
    products = query.paginate(page=page, per_page=per_page)
    
    return jsonify({
        'products': [p.to_dict() for p in products.items],
        'total': products.total,
        'pages': products.pages,
        'current_page': page
    }), 200

@products_bp.route('/search', methods=['GET'])
def search():
    query_str = request.args.get('q', '', type=str)
    
    if not query_str:
        return jsonify({'error': 'Search query required'}), 400
    
    products = Product.query.filter(
        (Product.name.ilike(f'%{query_str}%')) |
        (Product.description.ilike(f'%{query_str}%'))
    ).all()
    
    return jsonify({
        'query': query_str,
        'results': [p.to_dict() for p in products],
        'count': len(products)
    }), 200

@products_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict()), 200

@products_bp.route('/category/<string:category>', methods=['GET'])
def get_by_category(category):
    products = Product.query.filter_by(category=category).all()
    
    return jsonify({
        'category': category,
        'products': [p.to_dict() for p in products],
        'count': len(products)
    }), 200
