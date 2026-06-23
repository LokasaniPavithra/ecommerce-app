from flask import Flask, render_template, request, redirect, session
from bson.objectid import ObjectId

from config import (
    SECRET_KEY,
    ADMIN_EMAIL,
    ADMIN_PASSWORD
)

from database import (
    users,
    products,
    cart,
    orders
)

app = Flask(__name__)
app.secret_key = SECRET_KEY


# =========================
# HOME
# =========================

@app.route('/')
def home():

    all_products = list(products.find())

    return render_template(
        'index.html',
        products=all_products
    )


# =========================
# REGISTER
# =========================

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:

            return render_template(
                'register.html',
                error="Passwords do not match"
            )

        existing_user = users.find_one({
            "email": email
        })

        if existing_user:

            return render_template(
                'register.html',
                error="Email already exists"
            )

        users.insert_one({
            "name": name,
            "email": email,
            "password": password,
            "role": "user"
        })

        return redirect('/login')

    return render_template('register.html')


# =========================
# LOGIN
# =========================

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        user = users.find_one({
            "email": email,
            "password": password
        })

        if user:

            session['user_email'] = email
            session['user_name'] = user['name']

            return redirect('/products')

        return render_template(
            'login.html',
            error="Invalid Email or Password"
        )

    return render_template('login.html')


# =========================
# LOGOUT
# =========================

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')


# =========================
# PRODUCTS
# =========================

@app.route('/products')
def product_list():

    all_products = list(products.find())

    return render_template(
        'products.html',
        products=all_products
    )


# =========================
# ADD TO CART
# =========================

@app.route('/add-to-cart/<product_id>')
def add_to_cart(product_id):

    product = products.find_one({
        "_id": ObjectId(product_id)
    })

    if product:

        cart.insert_one({

            "product_id": str(product["_id"]),

            "product_name": product["name"],

            "price": product["price"],

            "quantity": 1

        })

    return redirect('/cart')


# =========================
# CART
# =========================

@app.route('/cart')
def view_cart():

    cart_items = list(cart.find())

    total_amount = 0

    for item in cart_items:

        total_amount += (
            item["price"] * item["quantity"]
        )

    return render_template(
        'cart.html',
        cart_items=cart_items,
        total_amount=total_amount
    )


# =========================
# REMOVE FROM CART
# =========================

@app.route('/remove-from-cart/<cart_id>')
def remove_from_cart(cart_id):

    cart.delete_one({
        "_id": ObjectId(cart_id)
    })

    return redirect('/cart')


# =========================
# CHECKOUT
# =========================

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():

    cart_items = list(cart.find())

    total_amount = 0

    for item in cart_items:

        total_amount += (
            item["price"] * item["quantity"]
        )

    if request.method == 'POST':

        orders.insert_one({

            "user_email": session.get(
                "user_email",
                "guest"
            ),

            "total_amount": total_amount,

            "status": "Pending"

        })

        cart.delete_many({})

        return redirect('/orders')

    return render_template(
        'checkout.html',
        total_items=len(cart_items),
        total_amount=total_amount
    )


# =========================
# ORDERS
# =========================

@app.route('/orders')
def view_orders():

    all_orders = list(
        orders.find()
    )

    return render_template(
        'orders.html',
        orders=all_orders
    )


# =========================
# ADMIN DASHBOARD
# =========================

@app.route('/admin-dashboard')
def admin_dashboard():

    all_products = list(
        products.find()
    )

    all_orders = list(
        orders.find()
    )

    total_products = len(
        all_products
    )

    total_orders = len(
        all_orders
    )

    pending_orders = len([
        order
        for order in all_orders
        if order.get("status") == "Pending"
    ])

    return render_template(
        'admin_dashboard.html',
        products=all_products,
        orders=all_orders,
        total_products=total_products,
        total_orders=total_orders,
        pending_orders=pending_orders
    )


# =========================
# ADD PRODUCT
# =========================

@app.route('/add-product', methods=['GET', 'POST'])
def add_product():

    if request.method == 'POST':

        products.insert_one({

            "name": request.form['name'],

            "description": request.form['description'],

            "price": int(
                request.form['price']
            ),

            "stock": int(
                request.form['stock']
            ),

            "image": request.form['image']

        })

        return redirect(
            '/admin-dashboard'
        )

    return render_template(
        'add_product.html'
    )


# =========================
# EDIT PRODUCT
# =========================

@app.route('/edit-product/<product_id>',
           methods=['GET', 'POST'])
def edit_product(product_id):

    product = products.find_one({
        "_id": ObjectId(product_id)
    })

    if request.method == 'POST':

        products.update_one(
            {
                "_id": ObjectId(product_id)
            },
            {
                "$set": {

                    "name":
                    request.form['name'],

                    "description":
                    request.form['description'],

                    "price":
                    int(request.form['price']),

                    "stock":
                    int(request.form['stock']),

                    "image":
                    request.form['image']
                }
            }
        )

        return redirect(
            '/admin-dashboard'
        )

    return render_template(
        'edit_product.html',
        product=product
    )


# =========================
# DELETE PRODUCT
# =========================

@app.route('/delete-product/<product_id>')
def delete_product(product_id):

    products.delete_one({
        "_id": ObjectId(product_id)
    })

    return redirect(
        '/admin-dashboard'
    )


# =========================
# RUN APPLICATION
# =========================

if __name__ == '__main__':
    app.run(debug=True)