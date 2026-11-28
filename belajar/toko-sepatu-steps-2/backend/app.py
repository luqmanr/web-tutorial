from flask import Flask, jsonify
from flask_cors import CORS
import json
import csv

app = Flask(__name__)
CORS(app)   # izinkan app Vue (localhost:5173 dst.) mengambil data dari sini

# Endpoint utama: baca products.json, keluarkan sebagai JSON
@app.route("/api/products")
def get_products():
    with open("data/products.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)

# Endpoint varian CSV (opsional): baca products.csv, tetap keluarkan JSON
@app.route("/api/products-csv")
def get_products_csv():
    with open("data/products.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:                 # semua nilai CSV = string, konversi dulu!
        r["harga"] = int(r["harga"])
        r["stock"] = int(r["stock"])
        r["rating"] = int(r["rating"])
        r["bestSeller"] = r["bestSeller"] == "true"   # "true" (string) → True (boolean)
    return jsonify(rows)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
