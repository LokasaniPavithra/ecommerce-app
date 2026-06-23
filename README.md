# E-Commerce Web Application

## Overview

The E-Commerce Web Application is a full-stack web application developed using Flask and MongoDB Atlas. It provides users with the ability to browse products, add items to a cart, place orders, and manage their accounts. An admin dashboard is included for product management and order tracking.

---

## Features

### User Features

* User Registration
* User Login & Logout
* View Products
* Add Products to Cart
* Remove Products from Cart
* Checkout System
* Order Placement
* View Order History

### Admin Features

* Admin Dashboard
* Add Products
* Edit Products
* Delete Products
* View Orders
* Product Inventory Management

---

## Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask

### Database

* MongoDB Atlas

### Other Tools

* Git
* GitHub
* VS Code

---

## Project Structure

```text
ecommerce-app/
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── login.css
│   │   ├── register.css
│   │   ├── dashboard.css
│   │   └── admin.css
│   │
│   └── js/
│       └── script.js
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── products.html
│   ├── cart.html
│   ├── checkout.html
│   ├── orders.html
│   ├── admin_dashboard.html
│   ├── add_product.html
│   └── edit_product.html
│
├── app.py
├── database.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/LokasaniPavithra/ecommerce-app.git
cd ecommerce-app
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
MONGO_URI=your_mongodb_connection_string

SECRET_KEY=your_secret_key

ADMIN_EMAIL=admin@gmail.com

ADMIN_PASSWORD=admin123
```

### Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Database Collections

### Users

```json
{
  "name": "Pavithra",
  "email": "user@gmail.com",
  "password": "password",
  "role": "user"
}
```

### Products

```json
{
  "name": "HP Laptop",
  "description": "16GB RAM, 512GB SSD",
  "price": 55000,
  "stock": 10,
  "image": "image_url"
}
```

### Cart

```json
{
  "product_name": "HP Laptop",
  "price": 55000,
  "quantity": 1
}
```

### Orders

```json
{
  "user_email": "user@gmail.com",
  "total_amount": 55000,
  "status": "Pending"
}
```

## Learning Outcomes

* Full-Stack Web Development
* Flask Framework
* MongoDB Atlas Integration
* User Authentication
* CRUD Operations
* Session Management
* Responsive Web Design
* Git & GitHub Version Control

---

## Author

**Pavithra Lokasani**

