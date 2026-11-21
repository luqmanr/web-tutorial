"""
python3 -m venv venv
source venv/bin/activate
pip install flask flask-cors
"""

from flask import Flask, jsonify
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return "this is an api"

@app.route("/api/products")
def get_products():
    products = [
        {
            "id": 1, 
            "name": "Nike", 
            "stock": 20,
            "price": 100000,
            "rating": 4.5,
            "image": "sepatu_1.jpg",
            "bestSeller": True
        },
        {
            "id": 2, 
            "name": "Adidas", 
            "stock": 15,
            "price": 250000,
            "rating": 4.0,
            "image": "sepatu_2.jpg",
            "bestSeller": False
        },
        {
            "id": 3, 
            "name": "Reebok", 
            "stock": 10,
            "price": 200000,
            "rating": 4.2,
            "image": "sepatu_1.jpg",
            "bestSeller": False
        },
        {
            "id": 4, 
            "name": "Puma", 
            "stock": 15,
            "price": 250000,
            "rating": 4.0,
            "image": "sepatu_2.jpg",
            "bestSeller": False
        },
    ]
    return jsonify(products)

if __name__ == '__main__':
    app.run(debug=True, port=7001)
