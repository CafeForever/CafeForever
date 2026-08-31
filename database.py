import sqlite3

conn = sqlite3.connect("cfc.db")
cursor = conn.cursor()




cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    mobile TEXT NOT NULL,
    password TEXT NOT NULL
)
""")




cursor.execute("""
CREATE TABLE IF NOT EXISTS food(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT UNIQUE NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL,
    gst REAL DEFAULT 5,
    image TEXT,
    description TEXT
)
""")




cursor.execute("""
CREATE TABLE IF NOT EXISTS cart(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT NOT NULL,
    price REAL NOT NULL,
    quantity INTEGER NOT NULL
)
""")




cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    mobile TEXT NOT NULL,
    email TEXT NOT NULL,
    address TEXT NOT NULL,
    city TEXT NOT NULL,
    payment TEXT NOT NULL,
    price REAL NOT NULL,
    order_date TEXT NOT NULL
)
""")



cursor.execute("""
CREATE TABLE IF NOT EXISTS admin(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

cursor.execute("""
INSERT OR IGNORE INTO admin(username,password)
VALUES('admin','admin123')
""")


cursor.executemany("""
INSERT OR IGNORE INTO food
(item_name,category,price,gst,image,description)
VALUES(?,?,?,?,?,?)
""",[
("Cheese Burger","Burger",149,5,
 "/static/images/burger1.jpg","Loaded Cheese Burger"),

("Veg Burger","Burger",129,5,
 "/static/images/burger2.jpg","Fresh Veg Burger"),

("Chicken Burger","Burger",179,5,
 "/static/images/burger3.jpg","Crispy Chicken Burger"),

("Double Cheese Burger","Burger",219,5,
 "/static/images/burger4.jpg","Double Cheese Burger")
])




cursor.executemany("""
INSERT OR IGNORE INTO food
(item_name,category,price,gst,image,description)
VALUES(?,?,?,?,?,?)
""",[
("Margherita Pizza","Pizza",299,5,
 "/static/images/pizza1.jpg","Classic Cheese Pizza"),

("Veg Pizza","Pizza",349,5,
 "/static/images/pizza2.jpg","Loaded Veg Pizza"),

("Farmhouse Pizza","Pizza",399,5,
 "/static/images/pizza3.jpg","Farmhouse Special"),

("Paneer Pizza","Pizza",449,5,
 "/static/images/pizza4.jpg","Paneer Cheese Pizza")
])



cursor.executemany("""
INSERT OR IGNORE INTO food
(item_name,category,price,gst,image,description)
VALUES(?,?,?,?,?,?)
""",[
("Cappuccino","Coffee",120,5,
 "/static/images/coffee1.jpg","Hot Cappuccino"),

("Latte","Coffee",140,5,
 "/static/images/coffee2.jpg","Creamy Latte"),

("Espresso","Coffee",110,5,
 "/static/images/coffee3.jpg","Strong Espresso"),

("Cold Coffee","Coffee",160,5,
 "/static/images/coffee4.jpg","Cold Coffee")
])




cursor.executemany("""
INSERT OR IGNORE INTO food
(item_name,category,price,gst,image,description)
VALUES(?,?,?,?,?,?)
""",[
("Veg Sandwich","Sandwich",99,5,
 "/static/images/sandwich1.jpg","Fresh Veg Sandwich"),

("Cheese Sandwich","Sandwich",129,5,
 "/static/images/sandwich2.jpg","Cheese Sandwich"),

("Grilled Sandwich","Sandwich",149,5,
 "/static/images/sandwich3.jpg","Grilled Sandwich"),

("Club Sandwich","Sandwich",179,5,
 "/static/images/sandwich4.jpg","Club Sandwich")
])




cursor.executemany("""
INSERT OR IGNORE INTO food
(item_name,category,price,gst,image,description)
VALUES(?,?,?,?,?,?)
""",[
("Chocolate Cake","Sweets",199,5,
 "/static/images/sweet1.jpg","Chocolate Cake"),

("Brownie","Sweets",149,5,
 "/static/images/sweet2.jpg","Chocolate Brownie"),

("Ice Cream","Sweets",99,5,
 "/static/images/sweet3.jpg","Vanilla Ice Cream"),

("Gulab Jamun","Sweets",89,5,
 "/static/images/sweet4.jpg","Soft Gulab Jamun")
])



cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_name TEXT NOT NULL,
    amount REAL NOT NULL,
    expense_date DATE DEFAULT CURRENT_DATE
)
""")




conn.commit()
conn.close()

print("✅ Cafe Forever Database Created Successfully!")