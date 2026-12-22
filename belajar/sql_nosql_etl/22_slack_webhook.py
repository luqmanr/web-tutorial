"""
Slack Webhook — kirim laporan penjualan ke channel Slack.

Cara pakai:
    1. Buat webhook di Slack:
       https://api.slack.com/apps → Incoming Webhooks
    2. export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/xxx/yyy/zzz"
    3. python 22_slack_webhook.py

Pakai urllib stdlib — tidak perlu library tambahan.
"""

import os
import sqlite3
import json
from datetime import datetime
from urllib.request import Request, urlopen
from urllib.error import URLError

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')

WEBHOOK_URL = os.getenv('SLACK_WEBHOOK_URL', '')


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
        SELECT product_name FROM top_products
        WHERE month = (SELECT MAX(month) FROM top_products) AND rank = 1
    ''').fetchone()

    conn.close()
    return latest, daily_total, top_branch, top_product


def build_slack_message(date, total, top_branch, top_product):
    blocks = [
        {
            'type': 'header',
            'text': {'type': 'plain_text', 'text': '📊 Laporan Penjualan Borma'}
        },
        {
            'type': 'section',
            'fields': [
                {'type': 'mrkdwn', 'text': f'*Tanggal:*\n{date}'},
                {'type': 'mrkdwn', 'text': f'*Total Penjualan:*\nRp {total:,}'},
            ]
        },
        {'type': 'divider'},
    ]

    if top_branch:
        blocks.append({
            'type': 'section',
            'fields': [
                {'type': 'mrkdwn', 'text': f'*🏪 Cabang Terbaik:*\n{top_branch[0]} — Rp {top_branch[1]:,}'},
            ]
        })

    if top_product:
        blocks.append({
            'type': 'section',
            'fields': [
                {'type': 'mrkdwn', 'text': f'*🏆 Produk Terlaris:*\n{top_product[0]}'},
            ]
        })

    blocks.append({
        'type': 'context',
        'elements': [
            {'type': 'mrkdwn', 'text': f'_Sumber: Reporting DB | {datetime.now().strftime("%Y-%m-%d %H:%M")}_'}
        ]
    })

    return {'blocks': blocks}


def send_slack(payload):
    if not WEBHOOK_URL:
        print('ERROR: Set SLACK_WEBHOOK_URL')
        print('  export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/xxx/yyy/zzz"')
        return False

    data = json.dumps(payload).encode()
    req = Request(WEBHOOK_URL, data=data, headers={'Content-Type': 'application/json'})

    try:
        resp = urlopen(req)
        print(f'Slack: {resp.read().decode()} ({resp.status})')
        return True
    except URLError as e:
        print(f'Error Slack: {e}')
        return False


def main():
    print('=== SLACK WEBHOOK ===')
    date, total, top_branch, top_product = get_data()
    print(f'  Data: {date}')

    message = build_slack_message(date, total, top_branch, top_product)
    send_slack(message)
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
