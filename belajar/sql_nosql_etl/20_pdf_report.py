"""
PDF Report — generate laporan penjualan format PDF.

2 metode:
  1. HTML → PDF via weasyprint (jika terinstall)
  2. Fallback: simpan sebagai HTML (bisa di-print ke PDF via browser)

Cara pakai:
    python 20_pdf_report.py
    # Output: exports/laporan_penjualan.pdf (atau .html fallback)
"""

import os
import sqlite3
import subprocess
import sys
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
OUTPUT_DIR = os.path.join(BASE, 'exports')
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data():
    conn = sqlite3.connect(REPORTING_DB)

    months = conn.execute('''
        SELECT year_month, SUM(total_sales) as total, SUM(total_qty) as qty,
               ROUND(AVG(avg_transaction), 0) as avg_tx
        FROM monthly_sales_summary
        GROUP BY year_month ORDER BY year_month
    ''').fetchall()

    branches = conn.execute('''
        SELECT branch_name, SUM(total_sales) as total, SUM(total_qty) as qty,
               ROUND(AVG(avg_transaction), 0) as avg_tx
        FROM monthly_sales_summary
        GROUP BY branch_name ORDER BY total DESC
    ''').fetchall()

    payment = conn.execute('''
        SELECT payment_method, SUM(total_amount) as total,
               SUM(transaction_count) as count
        FROM payment_method_summary
        GROUP BY payment_method ORDER BY total DESC
    ''').fetchall()

    top10 = conn.execute('''
        SELECT product_name, category_name, qty_sold, total_revenue
        FROM top_products
        WHERE month = (SELECT MAX(month) FROM top_products) AND rank <= 10
        ORDER BY rank
    ''').fetchall()

    conn.close()
    return months, branches, payment, top10


def build_html(months, branches, payment, top10):
    grand_total = sum(r[1] for r in months)
    grand_qty = sum(r[2] for r in months)

    month_rows = ''
    for ym, total, qty, avg_tx in months:
        month_rows += f'<tr><td>{ym}</td><td class="num">Rp {total:,}</td><td class="num">{qty:,}</td><td class="num">Rp {avg_tx:,.0f}</td></tr>'

    branch_rows = ''
    for i, (name, total, qty, avg_tx) in enumerate(branches, 1):
        medal = {1: '🥇', 2: '🥈', 3: '🥉'}.get(i, '')
        branch_rows += f'<tr><td>{medal} {name}</td><td class="num">Rp {total:,}</td><td class="num">{qty:,}</td><td class="num">Rp {avg_tx:,.0f}</td></tr>'

    pay_rows = ''
    for pm, total, count in payment:
        pct = total / grand_total * 100 if grand_total else 0
        pay_rows += f'<tr><td>{pm}</td><td class="num">Rp {total:,}</td><td class="num">{count:,}</td><td class="num">{pct:.1f}%</td></tr>'

    prod_rows = ''
    for prod, cat, qty, rev in top10:
        prod_rows += f'<tr><td>{prod}</td><td>{cat}</td><td class="num">Rp {rev:,}</td><td class="num">{qty:,}</td></tr>'

    return f'''<!DOCTYPE html>
<html>
<head><meta charset="UTF-8">
<style>
    @page {{ margin: 2cm; }}
    body {{ font-family: 'Helvetica', 'Arial', sans-serif; font-size: 11px; color: #333; line-height: 1.4; }}
    h1 {{ font-size: 20px; color: #1a56db; border-bottom: 3px solid #1a56db; padding-bottom: 8px; }}
    h2 {{ font-size: 14px; color: #333; margin: 20px 0 8px 0; border-bottom: 1px solid #ddd; padding-bottom: 4px; }}
    .subtitle {{ color: #888; font-size: 11px; margin-bottom: 20px; }}
    table {{ width: 100%; border-collapse: collapse; margin-bottom: 15px; }}
    th {{ background: #1a56db; color: white; padding: 6px 8px; font-size: 10px; text-align: left; }}
    td {{ padding: 5px 8px; border-bottom: 1px solid #eee; }}
    .num {{ text-align: right; font-family: 'Courier', monospace; }}
    .footer {{ text-align: center; color: #aaa; font-size: 9px; margin-top: 30px; border-top: 1px solid #ddd; padding-top: 10px; }}
    .summary {{ background: #f0f4ff; padding: 12px; border-radius: 6px; margin-bottom: 15px; }}
    .summary-grid {{ display: flex; justify-content: space-between; }}
    .summary-item {{ text-align: center; flex: 1; }}
    .summary-item .val {{ font-size: 16px; font-weight: bold; color: #1a56db; }}
    .summary-item .lbl {{ font-size: 9px; color: #888; }}
    tr:nth-child(even) {{ background: #f9f9f9; }}
</style>
</head>
<body>
    <h1>Laporan Penjualan Borma Retail</h1>
    <div class="subtitle">Periode: {months[0][0]} s.d. {months[-1][0]} | Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}</div>

    <div class="summary">
        <div class="summary-grid">
            <div class="summary-item">
                <div class="val">Rp {grand_total:,}</div>
                <div class="lbl">Total Penjualan</div>
            </div>
            <div class="summary-item">
                <div class="val">{grand_qty:,}</div>
                <div class="lbl">Total Barang Terjual</div>
            </div>
            <div class="summary-item">
                <div class="val">{len(branches)}</div>
                <div class="lbl">Cabang Aktif</div>
            </div>
            <div class="summary-item">
                <div class="val">{sum(r[2] for r in payment):,}</div>
                <div class="lbl">Total Transaksi</div>
            </div>
        </div>
    </div>

    <h2>Ringkasan Bulanan</h2>
    <table><thead><tr><th>Bulan</th><th>Penjualan</th><th>Qty</th><th>Rata-rata/Transaksi</th></tr></thead>
    <tbody>{month_rows}</tbody></table>

    <h2>Penjualan per Cabang</h2>
    <table><thead><tr><th>Cabang</th><th>Penjualan</th><th>Qty</th><th>Rata-rata/Transaksi</th></tr></thead>
    <tbody>{branch_rows}</tbody></table>

    <h2>Metode Pembayaran</h2>
    <table><thead><tr><th>Metode</th><th>Total</th><th>Transaksi</th><th>%</th></tr></thead>
    <tbody>{pay_rows}</tbody></table>

    <h2>Top 10 Produk Bulan {months[-1][0]}</h2>
    <table><thead><tr><th>Produk</th><th>Kategori</th><th>Revenue</th><th>Qty</th></tr></thead>
    <tbody>{prod_rows}</tbody></table>

    <div class="footer">Laporan otomatis dari Reporting DB &middot; ETL Pipeline &middot; Borma Retail 2026</div>
</body>
</html>'''


def html_to_pdf(html_path, pdf_path):
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'weasyprint', html_path, pdf_path],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            return True
        print(f'  weasyprint gagal: {result.stderr[:200]}')
        return False
    except FileNotFoundError:
        return False
    except Exception as e:
        print(f'  Error: {e}')
        return False


def main():
    print('=== PDF REPORT ===')
    months, branches, payment, top10 = load_data()
    print(f'  {len(months)} bulan, {len(branches)} cabang, {len(payment)} payment methods')

    html = build_html(months, branches, payment, top10)
    html_path = os.path.join(OUTPUT_DIR, 'laporan_penjualan.html')
    pdf_path = os.path.join(OUTPUT_DIR, 'laporan_penjualan.pdf')

    with open(html_path, 'w') as f:
        f.write(html)
    print(f'  HTML: {html_path}')

    if html_to_pdf(html_path, pdf_path):
        print(f'  PDF: {pdf_path}')
    else:
        print('  PDF: weasyprint tidak tersedia.')
        print('  Install: pip install weasyprint')
        print(f'  Konversi manual: buka {html_path} → Ctrl+P → Save as PDF')
        pdf_path = html_path + ' (buka di browser, print to PDF)'

    print(f'  {pdf_path}')
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
