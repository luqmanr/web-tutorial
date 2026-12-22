"""
Market Basket Analysis — produk yang sering dibeli bersamaan.

Menggunakan SQL self-join pada sales_items:
    "Orang yang beli X juga beli Y"

Cara pakai:
    python 15_market_basket.py
"""

import os
import sqlite3
from collections import Counter
from itertools import combinations

BASE = os.path.dirname(os.path.abspath(__file__))
MASTER_DB = os.path.join(BASE, 'data/master.db')


def analyze_market_basket(min_pair_count=5):
    conn = sqlite3.connect(MASTER_DB)
    cur = conn.cursor()

    print('=== MARKET BASKET ANALYSIS ===')
    print('Mencari produk yang sering dibeli bersamaan...\n')

    transactions = cur.execute('''
        SELECT si.sale_id, p.name
        FROM sales_items si
        JOIN products p ON si.product_id = p.id
        ORDER BY si.sale_id
    ''').fetchall()

    basket = {}
    for sale_id, product in transactions:
        basket.setdefault(sale_id, set()).add(product)

    print(f'  {len(basket)} transaksi dianalisis')

    pair_counts = Counter()
    product_counts = Counter()

    for items in basket.values():
        for p in items:
            product_counts[p] += 1
        for pair in combinations(sorted(items), 2):
            pair_counts[pair] += 1

    print(f'  {len(product_counts)} produk unik')
    print(f'  {len(pair_counts)} pasangan produk ditemukan')

    print(f'\n📊 TOP 10 PASANGAN PRODUK:')
    print(f'{"#":<3} {"Produk 1":<30} {"Produk 2":<30} {"Frekuensi":<12} {"Support":<10}')
    print('-' * 85)
    for i, ((p1, p2), count) in enumerate(pair_counts.most_common(10), 1):
        support = count / len(basket) * 100
        print(f'{i:<3} {p1:<30} {p2:<30} {count:<12} {support:.2f}%')

    print(f'\n📈 PRODUK PALING SERING DIBELI:')
    print(f'{"#":<3} {"Produk":<35} {"Frekuensi":<12} {"Dalam Transaksi":<18}')
    print('-' * 68)
    for i, (product, count) in enumerate(product_counts.most_common(10), 1):
        pct = count / len(basket) * 100
        print(f'{i:<3} {product:<35} {count:<12} {pct:.1f}%')

    # Confidence untuk Top 10 pairs
    print(f'\n🔗 CONFIDENCE (Top 10):')
    print(f'{"#":<3} {"Jika Beli":<30} {"Maka Juga Beli":<30} {"Confidence":<15}')
    print('-' * 78)
    for i, ((p1, p2), count) in enumerate(pair_counts.most_common(10), 1):
        conf_1_to_2 = count / product_counts[p1] * 100
        conf_2_to_1 = count / product_counts[p2] * 100
        print(f'{i:<3} {p1:<30} {p2:<30} {conf_1_to_2:.1f}% / {conf_2_to_1:.1f}%')

    conn.close()
    print('\n=== SELESAI ===')


if __name__ == '__main__':
    analyze_market_basket()
