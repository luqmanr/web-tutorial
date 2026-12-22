"""
Telegram Bot — kirim laporan harian penjualan ke Telegram.

Cara pakai:
    1. Buat bot di @BotFather, dapatkan TOKEN
    2. Dapatkan CHAT_ID (bisa dari @userinfobot)
    3. Simpan ke file .env atau edit variabel di bawah
    4. python 11_telegram_bot.py

Tidak perlu library tambahan — pakai urllib bawaan Python.
"""

import os
import sqlite3
import json
from datetime import datetime
from urllib.request import Request, urlopen
from urllib.error import URLError

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
MASTER_DB = os.path.join(BASE, 'data/master.db')

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID', '')


def get_daily_summary():
    conn = sqlite3.connect(REPORTING_DB)

    today_revenue = conn.execute('''
        SELECT SUM(total_sales) FROM daily_sales_by_branch
        WHERE date = (SELECT MAX(date) FROM daily_sales_by_branch)
    ''').fetchone()[0] or 0

    total_branches = conn.execute('''
        SELECT COUNT(DISTINCT branch_name) FROM daily_sales_by_branch
    ''').fetchone()[0] or 0

    top_branch = conn.execute('''
        SELECT branch_name, total_sales FROM daily_sales_by_branch
        WHERE date = (SELECT MAX(date) FROM daily_sales_by_branch)
        ORDER BY total_sales DESC LIMIT 1
    ''').fetchone()

    total_transactions = conn.execute('''
        SELECT SUM(transaction_count) FROM daily_sales_by_branch
        WHERE date = (SELECT MAX(date) FROM daily_sales_by_branch)
    ''').fetchone()[0] or 0

    top_product = conn.execute('''
        SELECT product_name, total_revenue FROM top_products
        WHERE month = (SELECT MAX(month) FROM top_products) AND rank = 1
        LIMIT 1
    ''').fetchone()

    payment_methods = conn.execute('''
        SELECT payment_method, SUM(total_amount) as total
        FROM payment_method_summary
        WHERE date = (SELECT MAX(date) FROM payment_method_summary)
        GROUP BY payment_method ORDER BY total DESC
    ''').fetchall()

    top_categories = conn.execute('''
        SELECT category_name, SUM(total_sales) as total
        FROM daily_sales_by_category
        WHERE date = (SELECT MAX(date) FROM daily_sales_by_category)
        GROUP BY category_name ORDER BY total DESC LIMIT 3
    ''').fetchall()

    conn.close()
    return {
        'revenue': today_revenue,
        'branches': total_branches,
        'top_branch': top_branch,
        'transactions': total_transactions,
        'top_product': top_product,
        'payment_methods': payment_methods,
        'top_categories': top_categories,
    }


def format_message(data):
    last_date = 'terakhir'
    lines = [
        f'📊 *Laporan Penjualan Borma*',
        f'_{datetime.now().strftime("%Y-%m-%d %H:%M")}_',
        '',
        f'💰 *Total Penjualan:* Rp {data["revenue"]:,}',
        f'🧾 *Transaksi:* {data["transactions"]:,}',
        f'🏪 *Cabang:* {data["branches"]}',
        '',
    ]

    if data['top_branch']:
        lines.append(f'🥇 *Cabang Terbaik:* {data["top_branch"][0]}')
        lines.append(f'   Rp {data["top_branch"][1]:,}')
        lines.append('')

    if data['top_product']:
        lines.append(f'🏆 *Produk Terlaris:* {data["top_product"][0]}')
        lines.append(f'   Rp {data["top_product"][1]:,}')
        lines.append('')

    if data['top_categories']:
        lines.append('📂 *Kategori Teratas:*')
        for cat in data['top_categories']:
            lines.append(f'   • {cat[0]}: Rp {cat[1]:,}')
        lines.append('')

    if data['payment_methods']:
        lines.append('💳 *Metode Pembayaran:*')
        for pm in data['payment_methods']:
            lines.append(f'   • {pm[0]}: Rp {pm[1]:,}')
        lines.append('')

    lines.append('_' * 30)
    lines.append('Sumber: Reporting DB | ETL tiap 15 menit')
    return '\n'.join(lines)


def send_telegram(message):
    if not TOKEN or not CHAT_ID:
        print('ERROR: Set TELEGRAM_BOT_TOKEN dan TELEGRAM_CHAT_ID')
        print('  export TELEGRAM_BOT_TOKEN="your_token"')
        print('  export TELEGRAM_CHAT_ID="your_chat_id"')
        return False

    url = f'https://api.telegram.org/bot{TOKEN}/sendMessage'
    payload = json.dumps({
        'chat_id': CHAT_ID,
        'text': message,
        'parse_mode': 'Markdown',
    }).encode()

    req = Request(url, data=payload, headers={'Content-Type': 'application/json'})
    try:
        resp = urlopen(req)
        result = json.loads(resp.read())
        if result.get('ok'):
            print('Pesan Telegram terkirim!')
            return True
        else:
            print(f'Gagal: {result}')
            return False
    except URLError as e:
        print(f'Error Telegram: {e}')
        return False


def main():
    print('=== TELEGRAM BOT ===')
    data = get_daily_summary()
    message = format_message(data)
    print(message)
    print()
    send_telegram(message)
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
