"""
Anomaly Detection — deteksi hari dengan penjualan tidak wajar.

Menggunakan SQL window functions:
  - Rata-rata geser 7 hari (rolling avg)
  - Standar deviasi
  - Flag anomaly: |sales - avg| > 2 * stddev

Cara pakai:
    python 12_anomaly_detection.py
"""

import os
import sqlite3

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')


def detect_anomalies():
    conn = sqlite3.connect(REPORTING_DB)
    cur = conn.cursor()

    print('=== ANOMALY DETECTION ===')
    print('Mendeteksi hari dengan penjualan tidak wajar...')

    anomalies = cur.execute('''
        WITH daily_totals AS (
            SELECT date, SUM(total_sales) as daily_total
            FROM daily_sales_by_branch
            GROUP BY date
        ),
        stats AS (
            SELECT date, daily_total,
                AVG(daily_total) OVER (
                    ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
                ) as rolling_avg_7d,
                AVG(daily_total * daily_total) OVER (
                    ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
                ) - AVG(daily_total) OVER (
                    ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
                ) * AVG(daily_total) OVER (
                    ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
                ) as rolling_var_7d
            FROM daily_totals
        )
        SELECT date, daily_total,
            ROUND(rolling_avg_7d, 0) as avg_7d,
            ROUND(MAX(0, rolling_var_7d), 0) as var_7d,
            CASE
                WHEN ABS(daily_total - rolling_avg_7d) > 2 * MAX(0, SQRT(rolling_var_7d))
                THEN '⚠️ ANOMALI'
                ELSE '✓ Normal'
            END as status
        FROM stats
        WHERE date >= (SELECT MIN(date) FROM daily_totals) AND rolling_var_7d IS NOT NULL
        ORDER BY date
    ''').fetchall()

    print(f'\nTotal {len(anomalies)} hari diperiksa')
    flagged = [a for a in anomalies if a[4] == '⚠️ ANOMALI']

    if flagged:
        print(f'\n⚠️  {len(flagged)} ANOMALI TERDETEKSI:')
        print(f'{"TANGGAL":<14} {"PENJUALAN":<18} {"RATA2 7H":<14} {"STATUS"}')
        print('-' * 60)
        for a in flagged:
            date_str = a[0]
            total = f'Rp {a[1]:,}'
            avg = f'Rp {a[2]:,}'
            print(f'{date_str:<14} {total:<18} {avg:<14} {a[4]}')
    else:
        print('✅ Tidak ada anomaly terdeteksi')

    print(f'\nContoh data normal:')
    normal = [a for a in anomalies if a[4] == '✓ Normal'][:5]
    for a in normal:
        date_str = a[0]
        total = f'Rp {a[1]:,}'
        avg = f'Rp {a[2]:,}'
        print(f'{date_str:<14} {total:<18} {avg:<14} {a[4]}')

    conn.close()
    print('\n=== SELESAI ===')


if __name__ == '__main__':
    detect_anomalies()
