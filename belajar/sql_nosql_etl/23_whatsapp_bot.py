"""
WhatsApp Bot — kirim laporan penjualan via WhatsApp.

3 metode (urut prioritas):
  1. Twilio API (whatsapp:+14155238886) — butuh akun Twilio
  2. pywhatsapp / web.whatsapp.com — butuh selenium
  3. Fallback: simpan ke file TXT untuk dikirim manual

Cara pakai (Twilio):
    export TWILIO_SID="your_account_sid"
    export TWILIO_TOKEN="your_auth_token"
    export TWILIO_WHATSAPP="+14155238886"
    export WHATSAPP_TO="+6281234567890"
    python 23_whatsapp_bot.py

Cara pakai (TXT fallback):
    python 23_whatsapp_bot.py
    # Output: exports/whatsapp_report.txt
"""

import os
import sqlite3
from datetime import datetime
import json

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
OUTPUT_DIR = os.path.join(BASE, 'exports')
os.makedirs(OUTPUT_DIR, exist_ok=True)

TWILIO_SID = os.getenv('TWILIO_SID', '')
TWILIO_TOKEN = os.getenv('TWILIO_TOKEN', '')
TWILIO_WHATSAPP = os.getenv('TWILIO_WHATSAPP', '+14155238886')
WHATSAPP_TO = os.getenv('WHATSAPP_TO', '')


def get_data():
    conn = sqlite3.connect(REPORTING_DB)

    latest = conn.execute(
        'SELECT MAX(date) FROM daily_sales_by_branch'
    ).fetchone()[0]

    daily_total = conn.execute('''
        SELECT SUM(total_sales) FROM daily_sales_by_branch WHERE date = ?
    ''', (latest,)).fetchone()[0] or 0

    top_branch = conn.execute('''
        SELECT branch_name, total_sales FROM daily_sales_by_branch
        WHERE date = ? ORDER BY total_sales DESC LIMIT 1
    ''', (latest,)).fetchone()

    top_product = conn.execute('''
        SELECT product_name, total_revenue FROM top_products
        WHERE month = (SELECT MAX(month) FROM top_products) AND rank = 1
    ''').fetchone()

    tx_count = conn.execute('''
        SELECT SUM(transaction_count) FROM daily_sales_by_branch WHERE date = ?
    ''', (latest,)).fetchone()[0] or 0

    conn.close()
    return latest, daily_total, top_branch, top_product, tx_count


def format_text(date, total, top_branch, top_product, tx_count):
    lines = [
        '📊 LAPORAN PENJUALAN BORMA',
        f'🗓 {date}',
        '',
        f'💰 Total: Rp {total:,}',
        f'🧾 Transaksi: {tx_count:,}',
        '',
    ]
    if top_branch:
        lines.append(f'🏪 Terbaik: {top_branch[0]} (Rp {top_branch[1]:,})')
    if top_product:
        lines.append(f'🏆 Produk: {top_product[0]} (Rp {top_product[1]:,})')
    lines.append('')
    lines.append('_Laporan otomatis dari Reporting DB_')
    return '\n'.join(lines)


def send_twilio(text):
    try:
        from urllib.request import Request, urlopen
        from urllib.parse import urlencode

        if not all([TWILIO_SID, TWILIO_TOKEN, WHATSAPP_TO]):
            return False

        url = f'https://api.twilio.com/2010-04-01/Accounts/{TWILIO_SID}/Messages.json'
        data = urlencode({
            'From': f'whatsapp:{TWILIO_WHATSAPP}',
            'To': f'whatsapp:{WHATSAPP_TO}',
            'Body': text,
        }).encode()

        import base64
        auth = base64.b64encode(f'{TWILIO_SID}:{TWILIO_TOKEN}'.encode()).decode()
        req = Request(url, data=data)
        req.add_header('Authorization', f'Basic {auth}')
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')

        resp = urlopen(req)
        result = json.loads(resp.read())
        print(f'WhatsApp terkirim ke {WHATSAPP_TO} (Twilio SID: {result.get("sid", "?")})')
        return True
    except Exception as e:
        print(f'Twilio gagal: {e}')
        return False


def save_fallback(text):
    path = os.path.join(OUTPUT_DIR, 'whatsapp_report.txt')
    with open(path, 'w') as f:
        f.write(text)
    print(f'  Fallback TXT: {path}')
    print(f'  Kirim manual: copy paste ke WhatsApp')
    return True


def main():
    print('=== WHATSAPP BOT ===')
    date, total, top_branch, top_product, tx_count = get_data()
    print(f'  Data: {date}')

    text = format_text(date, total, top_branch, top_product, tx_count)
    print(f'\nPesan:')
    print(text)
    print()

    if TWILIO_SID and WHATSAPP_TO:
        send_twilio(text)
    else:
        print('  Twilio tidak dikonfigurasi.')
        print('  Set TWILIO_SID, TWILIO_TOKEN, WHATSAPP_TO untuk kirim via WhatsApp')
        save_fallback(text)

    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
