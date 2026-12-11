# FoodHub – Online Food Delivery System

A small database-driven food ordering web application built with Django.

## Features
- Customer registration, login and logout
- Browse restaurants and their available food items
- Food item detail page and order checkout
- Customer order history and order details
- Staff-only food item CRUD (create, read, update, delete)
- Django admin management for restaurants, food items, orders and order lines
- SQLite database and optional restaurant/food image uploads

## Requirements
- Python 3.10+
- pip

## Setup (Windows PowerShell)
```powershell
py -m venv venv
.env\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py manage.py makemigrations menu orders
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```
Open http://127.0.0.1:8000/

## First-time setup
1. Visit `/admin/` and log in with the superuser.
2. Add a few Restaurant records.
3. Add FoodItem records and connect each item to a restaurant.
4. Register a normal customer account from `/accounts/signup/`.
5. Browse the menu and place an order.

## Main URL routes
- `/` – Home
- `/restaurants/` – Restaurant list
- `/restaurants/<id>/` – Restaurant detail and menu
- `/food/<id>/` – Food detail
- `/food/add/` – Staff-only create form
- `/food/<id>/edit/` – Staff-only update form
- `/food/<id>/delete/` – Staff-only delete confirmation
- `/accounts/signup/` – Registration
- `/accounts/login/` – Login
- `/orders/checkout/<food_id>/` – Checkout (login required)
- `/orders/history/` – Customer order history
- `/admin/` – Django administration

## Apps and models
- `accounts`: signup form and authentication views; uses Django's built-in User model.
- `menu`: `Restaurant` and `FoodItem` models; food item CRUD.
- `orders`: `Order` and `OrderItem` models; checkout and order history.

## GitHub
Create a GitHub repository, then run:
```bash
git init
git add .
git commit -m "Initial FoodHub Django project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Every group member should make commits using their own GitHub account. Do not claim commits that were not made.

## Notes
- This is an academic development build. `DEBUG=True` and the development secret key must be changed before public production deployment.
- Bootstrap is loaded from its CDN, so the layout uses an internet connection for Bootstrap styling.
- The database file is included as an initial empty SQLite database. Run migrations before first use.
## Project Testing

- Checked restaurant listings.
- Checked food item listings.
- Tested restaurant and food images.