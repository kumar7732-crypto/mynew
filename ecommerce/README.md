# Ecommerce Website

A comprehensive Flask-based ecommerce platform with product catalog, shopping cart, user authentication, and payment processing.

## Features

- **User Authentication**: Register and login with password hashing
- **Product Catalog**: Browse products with search and category filtering
- **Shopping Cart**: Add/remove items, manage quantities
- **Checkout System**: Create orders with shipping information
- **Payment Integration**: Stripe integration for secure payments
- **Admin Panel**: Manage products, orders, and user accounts
- **Order Management**: Track orders and update order status
- **Database**: PostgreSQL with SQLAlchemy ORM

## Project Structure

```
ecommerce/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── models/
│   ├── user.py           # User model
│   ├── product.py        # Product model
│   ├── cart.py           # CartItem model
│   └── order.py          # Order and OrderItem models
├── routes/
│   ├── auth.py           # Authentication endpoints
│   ├── products.py       # Product endpoints
│   ├── cart.py           # Shopping cart endpoints
│   ├── orders.py         # Order and payment endpoints
│   └── admin.py          # Admin management endpoints
```

## Installation

1. **Clone or download the project**

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure PostgreSQL Database**
   - Create a PostgreSQL database named `ecommerce_db`
   - Update `.env` with your database credentials:
     ```
     DATABASE_URL=postgresql://user:password@localhost:5432/ecommerce_db
     ```

5. **Set environment variables in `.env`**
   ```
   SECRET_KEY=your-secure-secret-key
   STRIPE_PUBLIC_KEY=your_stripe_public_key
   STRIPE_SECRET_KEY=your_stripe_secret_key
   ```

6. **Initialize the database**
   ```bash
   python app.py
   ```

## Running the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `POST /auth/logout` - Logout user
- `GET /auth/profile` - Get user profile

### Products
- `GET /products/` - Get all products (paginated)
- `GET /products/search?q=query` - Search products
- `GET /products/<id>` - Get product details
- `GET /products/category/<category>` - Get products by category

### Shopping Cart
- `GET /cart/` - Get current cart
- `POST /cart/add` - Add item to cart
- `PUT /cart/<item_id>` - Update cart item quantity
- `DELETE /cart/<item_id>` - Remove item from cart
- `DELETE /cart/clear` - Clear entire cart

### Orders
- `GET /orders/` - Get user orders
- `GET /orders/<order_id>` - Get order details
- `POST /orders/checkout` - Create order
- `POST /orders/<order_id>/payment` - Process payment

### Admin
- `POST /admin/products` - Create product
- `PUT /admin/products/<id>` - Update product
- `DELETE /admin/products/<id>` - Delete product
- `GET /admin/orders` - Get all orders
- `PUT /admin/orders/<id>/status` - Update order status
- `GET /admin/users` - Get all users
- `GET /admin/stats` - Get dashboard statistics

## Example Usage

### Register User
```bash
curl -X POST http://localhost:5000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "secure_password",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Search Products
```bash
curl http://localhost:5000/products/search?q=laptop
```

### Add to Cart
```bash
curl -X POST http://localhost:5000/cart/add \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "quantity": 2
  }'
```

### Create Order
```bash
curl -X POST http://localhost:5000/orders/checkout \
  -H "Content-Type: application/json" \
  -d '{
    "shipping_address": "123 Main St, City, State 12345"
  }'
```

## Security Considerations

- Change `SECRET_KEY` in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement rate limiting
- Add CORS if needed for frontend integration
- Validate all user inputs
- Use strong passwords
- Regular security updates

## Dependencies

- Flask: Web framework
- Flask-SQLAlchemy: ORM
- Flask-Login: User session management
- Flask-WTF: Form handling
- Werkzeug: Utilities for WSGI
- Stripe: Payment processing
- psycopg2: PostgreSQL adapter
- python-dotenv: Environment variable management

## Future Enhancements

- Email notifications for orders
- Product reviews and ratings
- Wishlist functionality
- Inventory management
- Multiple payment methods
- Email verification
- Two-factor authentication
- Product recommendations
- Analytics dashboard

## License

This project is open source and available under the MIT License.
