# Momoizza 🍕🥟

Momoizza is a Flask-based food ordering web application that combines a Python Flask backend with a MySQL database. The application provides a complete food-ordering workflow with user registration and login, food categories, shopping cart management, payment selection, and customer reviews.

## Features

* User registration and login
* Food category pages for Momos and Pizzas
* Add items to cart
* Update item quantities
* Remove items from cart
* Shopping cart total calculation
* Payment selection flow
* Customer reviews and ratings
* Review deletion with user authorization
* MySQL database integration
* Session-based user authentication

## Technology Stack

* **Backend:** Python, Flask
* **Database:** MySQL
* **Database Integration:** Flask-MySQLdb / MySQL Connector
* **Templating:** Jinja2
* **Frontend:** HTML, CSS, JavaScript
* **Development Server:** Flask

## Database

The project uses a MySQL database named `momoizza_store`. The database structure includes tables for users, products, and cart items, with relationships between users and products through the cart.

## Backend

The Flask application defines routes for the home page, food categories, cart operations, authentication, payment, reviews, and logout.

## Dependencies

The project uses Flask 3.0.3 along with Flask-MySQLdb, mysqlclient, mysql-connector-python, Werkzeug, Jinja2, and related Flask dependencies.
