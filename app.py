from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = "momoizza_secret"

# ----------------- MYSQL CONFIGURATION -----------------
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Ujjwal@12305'
app.config['MYSQL_DB'] = 'momoizza_store'

mysql = MySQL(app)

# ----------------- HOME PAGE -----------------
@app.route('/')
def index():
    return render_template('index.html', active_page='home')


# ----------------- CATEGORY PAGES -----------------
@app.route('/momos')
def momos():
    return render_template('momos.html', active_page='momos')

@app.route('/pizzas')
def pizzas():
    return render_template('pizzas.html', active_page='pizzas')


# ----------------- CART PAGE -----------------
@app.route('/cart')
def cart():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM cart")
    rows = cur.fetchall()
    cur.close()

    cart_items = [
        {
            "id": row[0],
            "item_name": row[1],
            "category": row[2],
            "item_price": float(row[3]),
            "quantity": row[4],
        }
        for row in rows
    ]

    total_price = sum(item["item_price"] * item["quantity"] for item in cart_items)

    return render_template("cart.html",
                           cart_items=cart_items,
                           total_price=total_price,
                           active_page='cart')


# ----------------- ADD TO CART -----------------
@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    # Use .get() to avoid KeyError
    item_name = request.form.get('item_name', 'Unknown Item')
    category = request.form.get('category', 'Unknown')   # Default 'Unknown'
    item_price = float(request.form.get('item_price', 0))
    quantity = int(request.form.get('quantity', 1))

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO cart (item_name, category, item_price, quantity) VALUES (%s, %s, %s, %s)",
        (item_name, category, item_price, quantity)
    )
    mysql.connection.commit()
    cur.close()

    return redirect(url_for('cart'))



# ----------------- UPDATE CART ITEM QUANTITY -----------------
@app.route('/update_quantity/<int:item_id>', methods=['POST'])
def update_quantity(item_id):
    new_quantity = int(request.form['quantity'])

    cur = mysql.connection.cursor()
    cur.execute("UPDATE cart SET quantity=%s WHERE id=%s", (new_quantity, item_id))
    mysql.connection.commit()
    cur.close()

    return jsonify({"success": True})


# ----------------- REMOVE FROM CART -----------------
@app.route('/remove_from_cart/<int:item_id>', methods=['POST'])
def remove_from_cart(item_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM cart WHERE id=%s", (item_id,))
    mysql.connection.commit()
    cur.close()
    return jsonify({"success": True})


# ----------------- LOGIN -----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s AND password=%s",
                    (email, password))
        user = cur.fetchone()
        cur.close()

        if user:
            session['username'] = email
            flash("Login successful!", "success")
            return redirect(url_for('index'))
        else:
            flash("Invalid email or password!", "danger")

    return render_template("login.html", active_page='login')


# ----------------- SIGNUP -----------------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        confirm = request.form['confirm_password']

        if password != confirm:
            flash("Passwords do not match!", "danger")
            return redirect(url_for('signup'))

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                    (name, email, password))
        mysql.connection.commit()
        cur.close()

        flash("Account created successfully!", "success")
        return redirect(url_for('login'))

    return render_template("signup.html", active_page='signup')


# ----------------- PAYMENT PAGE -----------------
@app.route('/payment', methods=['GET', 'POST'])
def payment():
    if request.method == 'POST':
        method = request.form.get('payment_method')
        flash(f"Payment successful using {method.upper()}!", "success")
        return redirect(url_for('index'))

    return render_template("payment.html", active_page='payment')


# ----------------- REVIEWS -----------------
@app.route('/reviews', methods=['GET', 'POST'])
def reviews():
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        rating = request.form['rating']
        review = request.form['review']
        username = session.get('username', 'Guest')

        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO reviews (name, category, rating, review, username) VALUES (%s, %s, %s, %s, %s)",
            (name, category, rating, review, username)
        )
        mysql.connection.commit()
        cur.close()

        flash("Review added successfully!", "success")
        return redirect(url_for('reviews'))

    cur = mysql.connection.cursor()
    cur.execute("SELECT id, name, category, rating, review, username FROM reviews")
    reviews = cur.fetchall()
    cur.close()

    return render_template("reviews.html",
                           reviews=reviews,
                           active_page='reviews')


# ----------------- DELETE REVIEW -----------------
@app.route('/delete_review/<int:id>', methods=['POST'])
def delete_review(id):
    username = session.get('username')

    cur = mysql.connection.cursor()
    cur.execute("SELECT username FROM reviews WHERE id=%s", (id,))
    review = cur.fetchone()

    if review and username == review[0]:
        cur.execute("DELETE FROM reviews WHERE id=%s", (id,))
        mysql.connection.commit()
        cur.close()
        return jsonify({"success": True})
    else:
        cur.close()
        return jsonify({"success": False, "error": "Not allowed"})


# ----------------- LOGOUT -----------------
@app.route('/logout')
def logout():
    session.pop('username', None)
    flash("Logged out successfully!", "info")
    return redirect(url_for('index'))


# ----------------- RUN APPLICATION -----------------
if __name__ == "__main__":
    app.run(debug=True)
