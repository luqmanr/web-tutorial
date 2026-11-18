from flask import Flask, jsonify
from flask_cors import CORS
import json
import csv

app = Flask(__name__)
CORS(app)   # izinkan app Vue (localhost:5173) mengambil data dari sini

# Endpoint utama: baca produk.json, keluarkan sebagai JSON
@app.route("/api/produk")
def ambil_produk():
    with open("data/produk.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)

# Endpoint varian CSV (opsional): baca produk.csv, tetap keluarkan JSON
@app.route("/api/produk-csv")
def ambil_produk_csv():
    with open("data/produk.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:                 # semua nilai CSV = string, konversi dulu!
        r["id"] = int(r["id"])
        r["harga"] = int(r["harga"])
        r["stok"] = int(r["stok"])
    return jsonify(rows)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
