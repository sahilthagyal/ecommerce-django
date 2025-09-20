# eCommerce Django Project

A fully functional **eCommerce website** built using **Django**. This project supports both **guest checkout** and **registered users**, with a cart system, product management, and **PayPal integration** for payments.

---

## Features

- User authentication (login/signup)  
- Guest checkout supported  
- Add, remove, or update items in the cart  
- Order summary and checkout page  
- PayPal payment integration  
- Cart persistence for logged-in and guest users  
- Shipping address management  
- Admin panel for managing products, orders, and customers  
- Responsive design using Bootstrap 5  

---

## Technologies Used

- **Backend:** Django 4.x  
- **Database:** MySQL  
- **Frontend:** HTML, CSS, Bootstrap 5, JavaScript  
- **Payment Gateway:** PayPal  
- **Others:** JSON for cart management, Django ORM  

---

## Requirements

- Python 3.10+  
- Django 4.x  
- MySQL server installed and running  
- pip (Python package manager)  

---

## Installation & Setup

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd <your-repo-folder>

2. Create a virtual environment
python -m venv env

3. Activate the virtual environment

Windows:

env\Scripts\activate


Linux/Mac:

source env/bin/activate

4. Install dependencies
pip install -r requirements.txt

5. Configure MySQL Database

Create a database in MySQL, e.g., ecommerce_db

Update settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'ecommerce_db',
        'USER': 'your_mysql_user',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

6. Apply migrations
python manage.py makemigrations
python manage.py migrate

7. Create a superuser (for admin panel)
python manage.py createsuperuser

8. Run the development server
python manage.py runserver

9. Open the website

Visit http://127.0.0.1:8000
 in your browser

How to Use

Store: Browse products and add items to the cart

Cart: Update quantity or remove items

Checkout: Fill shipping info (if required) and proceed with payment

Guest Checkout: Works without logging in

Admin Panel: Manage products, orders, and users at http://127.0.0.1:8000/admin

Notes

Cart for guest users is stored in cookies

Cart for logged-in users is stored in the database

PayPal integration requires your PayPal client ID in the checkout page

Project Structure
ecomapp2/             # Main Django app
├── static/           # CSS, JS, images
├── templates/        # HTML templates
├── models.py         # Database models
├── views.py          # Views and business logic
├── utils.py          # Cart and guest order helpers
└── urls.py           # URL routing

Contribution

> Fork the repository

> Create a new branch

> Make your changes

> Commit and push

> Open a pull request
