"""
Email Report — kirim laporan penjualan harian via email (SMTP).

Cara pakai:
    1. Set environment variables:
       export SMTP_HOST="smtp.gmail.com"
       export SMTP_PORT="587"
       export SMTP_USER="your_email@gmail.com"
       export SMTP_PASS="your_app_password"
       export REPORT_TO="manager@borma.co.id"

    2. python 18_email_report.py

Pakai stdlib smtplib — tidak perlu library tambahan.
"""

import os
import sqlite3
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')

SMTP_HOST = os.getenv('SMTP_HOST', '')
SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
SMTP_USER = os.getenv('SMTP_USER', '')
SMTP_PASS = os.getenv('SMTP_PASS', '')
REPORT_TO = os.getenv('REPORT_TO', '')


def load_report_data():
    conn = sqlite3.connect(REPORTING_DB)

    latest_date = conn.execute(
        'SELECT MAX(date) FROM daily_sales_by_branch'
    ).fetchone()[0]

    branch_data = conn.execute('''
        SELECT branch_name, total_sales, transaction_count
        FROM daily_sales_by_branch
        WHERE date = ?
        ORDER BY total_sales DESC
    ''', (latest_date,)).fetchall()

    category_data = conn.execute('''
        SELECT category_name, total_sales, qty_sold
        FROM daily_sales_by_category
        WHERE date = ?
        ORDER BY total_sales DESC
    ''', (latest_date,)).fetchall()

    top_products = conn.execute('''
        SELECT product_name, category_name, total_revenue, qty_sold
        FROM top_products
        WHERE month = (SELECT MAX(month) FROM top_products) AND rank <= 5
        ORDER BY rank
    ''').fetchall()

    monthly_total = conn.execute('''
        SELECT SUM(total_sales) FROM monthly_sales_summary
        WHERE year_month = (SELECT MAX(year_month) FROM monthly_sales_summary)
    ''').fetchone()[0] or 0

    conn.close()
    return latest_date, branch_data, category_data, top_products, monthly_total


def build_html(date, branches, categories, top5, monthly_total):
    total_sales = sum(r[1] for r in branches)
    total_tx = sum(r[2] for r in branches)

    branch_rows = ''
    for i, (name, sales, txs) in enumerate(branches, 1):
        badge = '🥇' if i == 1 else f'#{i}'
        branch_rows += f'''
        <tr>
            <td>{badge}</td>
            <td>{name}</td>
            <td class="num">Rp {sales:,}</td>
            <td class="num">{txs:,}</td>
        </tr>'''

    cat_rows = ''
    for name, sales, qty in categories:
        cat_rows += f'''
        <tr>
            <td>{name}</td>
            <td class="num">Rp {sales:,}</td>
            <td class="num">{qty:,}</td>
        </tr>'''

    prod_rows = ''
    for prod, cat, rev, qty in top5:
        prod_rows += f'''
        <tr>
            <td>{prod}</td>
            <td>{cat}</td>
            <td class="num">Rp {rev:,}</td>
            <td class="num">{qty:,}</td>
        </tr>'''

    summary_color = '#28a745' if total_sales > monthly_total / 30 else '#ffc107'
    summary_icon = '📈' if total_sales > monthly_total / 30 else '📊'

    return f'''<!DOCTYPE html>
<html>
<head><meta charset="UTF-8">
<style>
    body {{ font-family: Arial, sans-serif; background: #f8f9fa; margin: 0; padding: 20px; }}
    .container {{ max-width: 700px; margin: 0 auto; background: white; border-radius: 8px;
                  padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
    h1 {{ color: #333; font-size: 22px; margin: 0 0 5px 0; }}
    .date {{ color: #888; font-size: 13px; margin-bottom: 20px; }}
    .summary {{ background: {summary_color}; color: white; padding: 15px 20px; border-radius: 8px;
                margin-bottom: 25px; text-align: center; }}
    .summary .big {{ font-size: 28px; font-weight: bold; }}
    .summary .label {{ font-size: 12px; opacity: 0.9; }}
    table {{ width: 100%; border-collapse: collapse; margin-bottom: 25px; }}
    th {{ background: #f1f3f5; text-align: left; padding: 10px 12px; font-size: 12px;
          color: #555; text-transform: uppercase; }}
    td {{ padding: 8px 12px; border-bottom: 1px solid #eee; font-size: 14px; }}
    .num {{ text-align: right; font-family: monospace; }}
    .footer {{ text-align: center; color: #aaa; font-size: 11px; margin-top: 20px; }}
    h2 {{ font-size: 16px; color: #333; margin: 20px 0 10px 0; border-bottom: 2px solid #f1f3f5;
          padding-bottom: 5px; }}
</style>
</head>
<body>
<div class="container">
    <h1>{summary_icon} Laporan Penjualan Borma</h1>
    <div class="date">{date}</div>

    <div class="summary">
        <div class="label">Total Penjualan Hari Ini</div>
        <div class="big">Rp {total_sales:,}</div>
        <div class="label">{total_tx:,} transaksi dari {len(branches)} cabang</div>
    </div>

    <h2>🏪 Penjualan per Cabang</h2>
    <table>
        <thead><tr><th>#</th><th>Cabang</th><th>Penjualan</th><th>Transaksi</th></tr></thead>
        <tbody>{branch_rows}</tbody>
    </table>

    <h2>📂 Penjualan per Kategori</h2>
    <table>
        <thead><tr><th>Kategori</th><th>Penjualan</th><th>Qty</th></tr></thead>
        <tbody>{cat_rows}</tbody>
    </table>

    <h2>🏆 Top 5 Produk Bulan Ini</h2>
    <table>
        <thead><tr><th>Produk</th><th>Kategori</th><th>Revenue</th><th>Qty</th></tr></thead>
        <tbody>{prod_rows}</tbody>
    </table>

    <div class="footer">
        Laporan otomatis dari Reporting DB &middot;
        {datetime.now().strftime('%Y-%m-%d %H:%M')}
    </div>
</div>
</body>
</html>'''


def send_email(html_content):
    if not all([SMTP_HOST, SMTP_USER, SMTP_PASS, REPORT_TO]):
        print('ERROR: Set SMTP_HOST, SMTP_USER, SMTP_PASS, REPORT_TO')
        print('  export SMTP_HOST="smtp.gmail.com"')
        print('  export SMTP_USER="your_email@gmail.com"')
        print('  export SMTP_PASS="your_app_password"')
        print('  export REPORT_TO="manager@borma.co.id"')
        return False

    msg = MIMEMultipart('alternative')
    msg['Subject'] = f'📊 Laporan Penjualan Borma — {datetime.now().strftime("%Y-%m-%d")}'
    msg['From'] = SMTP_USER
    msg['To'] = REPORT_TO
    msg.attach(MIMEText(html_content, 'html'))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)
        print(f'Email terkirim ke {REPORT_TO}')
        return True
    except Exception as e:
        print(f'Gagal kirim email: {e}')
        return False


def main():
    print('=== EMAIL REPORT ===')
    date, branches, categories, top5, monthly_total = load_report_data()
    print(f'  Data: {date}')

    html = build_html(date, branches, categories, top5, monthly_total)

    preview_path = os.path.join(BASE, 'exports', 'email_report_preview.html')
    os.makedirs(os.path.join(BASE, 'exports'), exist_ok=True)
    with open(preview_path, 'w') as f:
        f.write(html)
    print(f'  Preview: {preview_path}')

    send_email(html)
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
