from flask import Flask, render_template, request, redirect, session, flash
import sqlite3

app = Flask(__name__,
template_folder="cafe/templates",
static_folder="cafe/static")

app.secret_key = "cfc_secret"


def get_db_connection():
    conn = sqlite3.connect("cfc.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/cart")
def cart():
    conn = get_db_connection()

    cart_items = conn.execute("SELECT * FROM cart").fetchall()

    subtotal = 0

    for item in cart_items:
        subtotal += item["price"] * item["quantity"]

    gst_amount = subtotal * 5 / 100
    grand_total = subtotal + gst_amount

    conn.close()

    return render_template(
        "cart.html",
        cart_items=cart_items,
        subtotal=subtotal,
        gst_amount=gst_amount,
        grand_total=grand_total
    )    

@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/admin")
def admin():
    return render_template("admin_login.html")


@app.route("/admin_login", methods=["POST"])
def admin_login():

    username = request.form["username"]
    password = request.form["password"]

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM admin WHERE username=? AND password=?",
        (username, password)
    )

    admin = cursor.fetchone()
    conn.close()

    if admin:
        return redirect("/admin_dashboard")

    flash("Invalid Username or Password")
    return redirect("/admin")



@app.route("/burger")
def burger():

    conn = get_db_connection()

    burgers = conn.execute(
        "SELECT * FROM food WHERE category='Burger' ORDER BY id"
    ).fetchall()

    conn.close()

    return render_template("burger.html", burgers=burgers)


@app.route("/pizza")
def pizza():

    conn = get_db_connection()

    pizzas = conn.execute(
        "SELECT * FROM food WHERE category='Pizza' ORDER BY id"
    ).fetchall()

    conn.close()

    return render_template("pizza.html", pizzas=pizzas)

@app.route("/coffee")
def coffee():

    conn = get_db_connection()

    coffees = conn.execute(
        "SELECT * FROM food WHERE category='Coffee' ORDER BY id"
    ).fetchall()

    conn.close()

    return render_template("coffee.html", coffees=coffees)

@app.route("/sandwich")
def sandwich():

    conn = get_db_connection()

    sandwiches = conn.execute(
        "SELECT * FROM food WHERE category='Sandwich' ORDER BY id"
    ).fetchall()

    conn.close()

    return render_template("sandwich.html", sandwiches=sandwiches)

@app.route("/sweets")
def sweets():

    conn = get_db_connection()

    sweets = conn.execute(
        "SELECT * FROM food WHERE category='Sweets' ORDER BY id"
    ).fetchall()

    conn.close()

    return render_template("sweets.html", sweets=sweets)

@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():


    item_name=request.form["item_name"]
    
    price=float(request.form["price"])

    gst=float(request.form["gst"])

    quantity=int(request.form["quantity"])

    price=(price+(price*gst/100))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO cart(item_name,price,quantity)
    VALUES(?,?,?)
    """,(item_name,price,quantity))

    conn.commit()
    conn.close()

    flash("Item Added To Cart Successfully!")

    return redirect("/cart")

@app.route("/remove_cart/<int:id>")
def remove_cart(id):

    conn = get_db_connection()

    conn.execute("DELETE FROM cart WHERE id=?",(id,))

    conn.commit()
    conn.close()

    flash("Item Removed Successfully!")

    return redirect("/cart")

@app.route("/update_cart/<int:id>", methods=["POST"])
def update_cart(id):

    quantity = int(request.form["quantity"])

    conn = get_db_connection()

    conn.execute(
        "UPDATE cart SET quantity=? WHERE id=?",
        (quantity, id)
    )

    conn.commit()
    conn.close()

    flash("Quantity Updated Successfully!")

    return redirect("/cart")

@app.route("/order")
def order():
    conn = get_db_connection()

    cart_items = conn.execute("SELECT * FROM cart").fetchall()

    subtotal = 0

    for item in cart_items:
        subtotal += item["price"] * item["quantity"]

    gst_amount = subtotal * 5 / 100

    grand_total = subtotal + gst_amount

    conn.close()

    return render_template(
        "order.html",
        cart_items=cart_items,
        subtotal=subtotal,
        gst_amount=gst_amount,
        grand_total=grand_total
    )


@app.route("/order_success", methods=["POST"])
def order_success():

    name = request.form["name"]
    mobile = request.form["mobile"]
    email = request.form["email"]
    address = request.form["address"]
    city = request.form["city"]
    payment = request.form["payment"]

    from datetime import date
    today = date.today().strftime("%Y-%m-%d")

    conn = get_db_connection()
    cursor = conn.cursor()

    
    cursor.execute("""
    SELECT SUM(price * quantity)
    FROM cart
    """)

    subtotal = cursor.fetchone()[0] or 0

    gst_amount = subtotal * 5 / 100

    grand_total = subtotal + gst_amount


    cursor.execute("""
    INSERT INTO orders
    (name,mobile,email,address,city,payment,price,order_date)
    VALUES(?,?,?,?,?,?,?,?)
    """,(
        name,
        mobile,
        email,
        address,
        city,
        payment,
        grand_total,
        today
    ))


    cursor.execute("DELETE FROM cart")

    conn.commit()
    conn.close()

    return render_template("order_success.html")


@app.route("/admin_dashboard")
def admin_dashboard():

    from datetime import date

    conn = get_db_connection()
    cursor = conn.cursor()

    today = date.today().strftime("%Y-%m-%d")

  

    
    cursor.execute("SELECT COUNT(*) FROM orders")
    total_orders = cursor.fetchone()[0]

    
    cursor.execute("SELECT COUNT(*) FROM food")
    total_food = cursor.fetchone()[0]

    
    cursor.execute("""
        SELECT SUM(price)
        FROM orders
        WHERE order_date=?
    """, (today,))
    today_revenue = cursor.fetchone()[0] or 0

    
    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE expense_date=?
    """, (today,))
    today_expense = cursor.fetchone()[0] or 0

    
    today_profit = today_revenue - today_expense

    conn.close()

    return render_template(
        "admin_dashboard.html",
        total_orders=total_orders,
        total_food=total_food,
        today_revenue=today_revenue,
        today_expense=today_expense,
        today_profit=today_profit,
        today=today
    )


@app.route("/add_food", methods=["GET", "POST"])
def add_food():

    if request.method == "POST":

        item_name = request.form["item_name"]
        category = request.form["category"]
        price = float(request.form["price"])
        gst = float(request.form["gst"])
        image = request.form["image"]
        description = request.form["description"]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO food(item_name,category,price,gst,image,description)
        VALUES(?,?,?,?,?,?)
        """, (item_name, category, price, gst, image, description))

        conn.commit()
        conn.close()

        flash("Food Added Successfully!")
        return redirect("/manage_food")

    return render_template("add_food.html")




@app.route("/manage_food")
def manage_food():
    conn = get_db_connection()
    foods = conn.execute("SELECT * FROM food ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("manage_food.html", foods=foods)

@app.route("/edit_food/<int:id>", methods=["GET", "POST"])
def edit_food(id):

    conn = get_db_connection()

    if request.method == "POST":

        conn.execute("""
        UPDATE food
        SET item_name=?,
        category=?,
        price=?,
        gst=?,
        image=?,
        description=?
        WHERE id=?
        """,(
            
                request.form["item_name"],
                request.form["category"],
                request.form["price"],
                request.form["gst"],
                request.form["image"],
                request.form["description"],
                id
            
            ))

        conn.commit()
        conn.close()

        flash("Food Updated Successfully!")

        return redirect("/manage_food")

    food = conn.execute(
        "SELECT * FROM food WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit_food.html",
        food=food
    )

@app.route("/delete_food/<int:id>")
def delete_food(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM food WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    flash("Food Deleted Successfully!")

    return redirect("/manage_food")

from datetime import date

@app.route("/manage_expense")
def manage_expense():

    conn = get_db_connection()

    today = date.today().strftime("%Y-%m-%d")

    expenses = conn.execute("""
    SELECT *
    FROM expenses
    WHERE expense_date=?
    ORDER BY id DESC
    """,(today,)).fetchall()

    total_expense = conn.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE expense_date=?
    """,(today,)).fetchone()[0]

    if total_expense is None:
        total_expense = 0

    conn.close()

    return render_template(
        "manage_expense.html",
        expenses=expenses,
        total_expense=total_expense,
        today=today
    )


@app.route("/add_expense", methods=["POST"])
def add_expense():

    expense_name = request.form["expense_name"]
    amount = request.form["amount"]

    today = date.today().strftime("%Y-%m-%d")

    conn = get_db_connection()

    conn.execute("""
    INSERT INTO expenses(expense_name,amount,expense_date)
    VALUES(?,?,?)
    """,(expense_name,amount,today))

    conn.commit()
    conn.close()

    flash("Expense Added Successfully!")

    return redirect("/manage_expense")

    

@app.route("/delete_expense/<int:id>")
def delete_expense(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM expenses WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    flash("Expense Deleted Successfully!")

    return redirect("/manage_expense")



@app.route("/view_users")
def view_users():

    conn = get_db_connection()

    users = conn.execute(
        "SELECT * FROM users"
    ).fetchall()

    conn.close()

    return render_template(
        "view_users.html",
        users=users
    )


@app.route("/view_orders")
def view_orders():

    conn = get_db_connection()

    orders = conn.execute(
        "SELECT * FROM orders ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "view_orders.html",
        orders=orders
    )

if __name__ == "__main__":
    app.run(debug=True)