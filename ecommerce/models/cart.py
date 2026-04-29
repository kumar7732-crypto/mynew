from app import db

class CartItem(db.Model):
    __tablename__ = 'cart_items'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    quantity = db.Column(db.Integer, default=1, nullable=False)
    added_at = db.Column(db.DateTime, default=db.func.now())
    
    def get_subtotal(self):
        return self.product.price * self.quantity
    
    def __repr__(self):
        return f'<CartItem user_id={self.user_id} product_id={self.product_id}>'
