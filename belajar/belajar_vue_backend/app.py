"""
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install flask flask-cors
"""

from flask import Flask, jsonify
from flask_cors import CORS
import time
import sqlite3

app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return "this is an api"

@app.route("/api/products")
def get_products():
    conn = sqlite3.connect('products.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    products = []
    for row in rows:
        product = {
            "id": row[0],
            "name": row[1],
            "stock": row[2],
            "price": row[3],
            "rating": row[4],
            "image": row[5],
            "bestSeller": row[6]
        }
        products.append(product)
    conn.close()
    return jsonify(products)

if __name__ == '__main__':
    def init_db():
        conn = sqlite3.connect('products.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT,
                stock INTEGER,
                price REAL,
                rating REAL,
                image TEXT,
                bestSeller BOOLEAN
            )
        ''')
        conn.commit()
        conn.close()

    def populate_db():
        conn = sqlite3.connect('products.db')
        cursor = conn.cursor()
        products = [
            ("Product 1", 10, 19.99, 4.5, "sepatu_1.jpg", True),
            ("Product 2", 5, 29.99, 4.0, "sepatu_2.jpg", False),
            ("Product 3", 20, 9.99, 3.5, "sepatu_3.jpg", True),
            ("Product 4", 15, 14.99, 4.8, "sepatu_4.jpg", False),
            ("Product 5", 8, 24.99, 4.2, "sepatu_5.jpg", True)
        ]
        cursor.executemany('''
            INSERT INTO products (name, stock, price, rating, image, bestSeller)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', products)
        conn.commit()
        conn.close()

    init_db()
    populate_db()
    app.run(debug=True, port=7001)
