"""
Sales Forecasting — prediksi penjualan 7 hari ke depan.

Menggunakan 3 metode:
  1. Moving Average (7 hari)
  2. Exponential Smoothing
  3. Linear Regression (scikit-learn jika ada, numpy fallback)

Cara pakai:
    python 19_forecasting.py
    # Output: exports/forecast_chart.png + exports/forecast_report.html
"""

import os
import sqlite3
import numpy as np
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
OUTPUT_DIR = os.path.join(BASE, 'exports')
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_daily_sales():
    conn = sqlite3.connect(REPORTING_DB)
    rows = conn.execute('''
        SELECT date, SUM(total_sales) as daily_total
        FROM daily_sales_by_branch
        GROUP BY date
        ORDER BY date
    ''').fetchall()
    conn.close()
    return [(r[0], r[1]) for r in rows]


def moving_average(values, window=7):
    return np.concatenate([
        np.full(window - 1, np.nan),
        np.convolve(values, np.ones(window) / window, mode='valid')
    ])


def exponential_smoothing(values, alpha=0.3):
    result = [values[0]]
    for v in values[1:]:
        result.append(alpha * v + (1 - alpha) * result[-1])
    return result


def linear_regression_forecast(values, days_ahead=7):
    x = np.arange(len(values))
    y = np.array(values)

    coeffs = np.polyfit(x, y, 1)
    trend = np.poly1d(coeffs)

    last_x = len(values) - 1
    future_x = np.arange(last_x + 1, last_x + 1 + days_ahead)
    return trend(future_x), trend


def forecast_next_7_days(data):
    raw_values = [v for _, v in data]
    dates = [d for d, _ in data]

    ma = moving_average(raw_values)
    es = exponential_smoothing(raw_values)
    lr_forecast, trend_fn = linear_regression_forecast(raw_values, 7)

    last_date = datetime.strptime(dates[-1], '%Y-%m-%d')
    future_dates = [(last_date + timedelta(days=i + 1)).strftime('%Y-%m-%d')
                    for i in range(7)]

    last_ma = ma[~np.isnan(ma)][-1] if len(ma[~np.isnan(ma)]) > 0 else raw_values[-1]
    last_es = es[-1]

    forecast_ma = [last_ma] * 7
    forecast_es = [last_es] + [
        alpha * last_es + (1 - alpha) * raw_values[-1]
        for alpha in [0.3] * 6
    ]
    forecast_es = [last_es] * 7

    grand_total = sum(raw_values)
    avg_daily = grand_total / len(raw_values)

    return {
        'raw_values': raw_values,
        'dates': dates,
        'moving_avg': ma,
        'exp_smooth': es,
        'lr_forecast': lr_forecast,
        'future_dates': future_dates,
        'trend_fn': trend_fn,
        'avg_daily': avg_daily,
        'grand_total': grand_total,
    }


def create_forecast_chart(data):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    dates = data['dates']
    raw = data['raw_values']
    ma = data['moving_avg']
    es = data['exp_smooth']
    future = data['future_dates']
    lr_fc = data['lr_forecast']

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    fig.patch.set_facecolor('#f5f5f5')

    x = np.arange(len(dates))
    x_future = np.arange(len(dates), len(dates) + 7)

    ax1.plot(x, raw, 'o-', color='#636efa', linewidth=1.5, label='Aktual', alpha=0.7)
    ax1.plot(x, ma, '-', color='#ffa15a', linewidth=2, label='MA-7 Hari')
    ax1.plot(x, es, '--', color='#00cc96', linewidth=2, label='Exponential Smooth')
    ax1.axhline(y=data['avg_daily'], color='#ccc', linestyle=':', label=f'Rata-rata ({data["avg_daily"]:,.0f})')
    ax1.set_title('Penjualan Harian + Moving Average', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Revenue (Rp)')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'Rp {x:,.0f}'))

    ax2.plot(x[-14:], raw[-14:], 'o-', color='#636efa', linewidth=2, label='Aktual (14 hari)')
    ax2.plot(x_future, lr_fc, 's--', color='#ef553b', linewidth=2, label='Prediksi LR')

    fill_x = np.concatenate([x_future, x_future[::-1]])
    fill_y = np.concatenate([lr_fc * 0.85, (lr_fc * 1.15)[::-1]])
    ax2.fill(fill_x, fill_y, alpha=0.15, color='#ef553b', label='Interval ±15%')

    ax2.axvline(x=len(dates) - 1, color='#333', linestyle='-', linewidth=1, alpha=0.5)
    ax2.text(len(dates) - 0.5, ax2.get_ylim()[1], 'SEKARANG', rotation=90,
             color='#333', fontweight='bold', fontsize=10)

    ax2.set_title('Prediksi 7 Hari ke Depan (Linear Regression)', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Hari')
    ax2.set_ylabel('Revenue (Rp)')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'Rp {x:,.0f}'))

    # Label future dates
    ax2.set_xticks(list(range(len(dates) - 14, len(dates) + 7)))
    ax2.set_xticklabels(
        dates[-14:] + future,
        rotation=45, ha='right', fontsize=8
    )

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, 'forecast_chart.png')
    plt.savefig(path, dpi=120)
    print(f'Chart saved: {path}')
    plt.close()


def generate_report(data):
    total_trend = data['lr_forecast'][-1] - data['raw_values'][-1]
    trend_direction = '📈 naik' if total_trend > 0 else '📉 turun'

    report_path = os.path.join(OUTPUT_DIR, 'forecast_report.html')
    html = f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Forecast Report</title>
<style>
    body {{ font-family: Arial, sans-serif; background: #f8f9fa; padding: 20px; }}
    .container {{ max-width: 800px; margin: 0 auto; background: white; border-radius: 8px;
                  padding: 30px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
    h1 {{ color: #333; }}
    .stats {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin: 20px 0; }}
    .card {{ background: #f1f3f5; padding: 15px; border-radius: 8px; text-align: center; }}
    .card .val {{ font-size: 20px; font-weight: bold; color: #333; }}
    .card .lbl {{ font-size: 11px; color: #888; }}
    table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
    th {{ background: #f1f3f5; text-align: left; padding: 10px; font-size: 12px; color: #555; }}
    td {{ padding: 8px 10px; border-bottom: 1px solid #eee; }}
    .num {{ text-align: right; font-family: monospace; }}
    img {{ max-width: 100%; border-radius: 8px; margin: 20px 0; }}
</style>
</head>
<body>
<div class="container">
    <h1>🔮 Sales Forecast — Borma 2026</h1>
    <p>Berdasarkan data {len(data["dates"])} hari terakhir ({data["dates"][0]} s.d. {data["dates"][-1]})</p>

    <div class="stats">
        <div class="card">
            <div class="val">Rp {data['grand_total']:,}</div>
            <div class="lbl">Total Penjualan</div>
        </div>
        <div class="card">
            <div class="val">Rp {data['avg_daily']:,.0f}</div>
            <div class="lbl">Rata-rata Harian</div>
        </div>
        <div class="card">
            <div class="val">{trend_direction}</div>
            <div class="lbl">Trend 7 hari ke depan</div>
        </div>
    </div>

    <h2>Prediksi 7 Hari ke Depan</h2>
    <table>
        <thead><tr><th>Tanggal</th><th>Prediksi (Rp)</th><th>Interval Bawah</th><th>Interval Atas</th></tr></thead>
        <tbody>'''
    for i, d in enumerate(data['future_dates']):
        pred = data['lr_forecast'][i]
        html += f'<tr><td>{d}</td><td class="num">Rp {pred:,.0f}</td><td class="num">Rp {pred*0.85:,.0f}</td><td class="num">Rp {pred*1.15:,.0f}</td></tr>'

    html += f'''</tbody></table>

    <img src="forecast_chart.png" alt="Forecast Chart">

    <p style="color: #888; font-size: 11px;">
        Metode: Linear Regression &middot; Interval: ±15% &middot;
        Dibuat: {datetime.now().strftime("%Y-%m-%d %H:%M")}
    </p>
</div>
</body>
</html>'''

    with open(report_path, 'w') as f:
        f.write(html)
    print(f'Report saved: {report_path}')


def main():
    print('=== FORECASTING ===')
    data = load_daily_sales()
    print(f'  {len(data)} hari data ({data[0][0]} s.d. {data[-1][0]})')

    result = forecast_next_7_days(data)
    create_forecast_chart(result)
    generate_report(result)

    print(f'\nPrediksi 7 hari:')
    print(f'{"Hari":<3} {"Tanggal":<14} {"Prediksi (Rp)"}')
    print('-' * 35)
    for i, d in enumerate(result['future_dates']):
        print(f'{i+1:<3} {d:<14} Rp {result["lr_forecast"][i]:,.0f}')

    print('\n=== SELESAI ===')


if __name__ == '__main__':
    main()
