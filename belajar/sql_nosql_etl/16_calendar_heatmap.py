"""
Calendar Heatmap — peta panas penjualan harian model GitHub contribution graph.

Menampilkan intensitas penjualan per hari dalam format kalender.
Warna hijau = penjualan tinggi, merah = penjualan rendah.

Cara pakai:
    python 16_calendar_heatmap.py
    # Output: exports/calendar_heatmap.png + exports/calendar_heatmap.html
"""

import os
import sqlite3
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
OUTPUT_DIR = os.path.join(BASE, 'exports')
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_daily_revenue():
    conn = sqlite3.connect(REPORTING_DB)
    rows = conn.execute('''
        SELECT date, SUM(total_sales) as daily_total
        FROM daily_sales_by_branch
        GROUP BY date
        ORDER BY date
    ''').fetchall()
    conn.close()
    return {r[0]: r[1] for r in rows}


def generate_calendar_html(daily_data):
    dates = sorted(daily_data.keys())
    if not dates:
        print('Tidak ada data!')
        return

    min_date = datetime.strptime(dates[0], '%Y-%m-%d')
    max_date = datetime.strptime(dates[-1], '%Y-%m-%d')

    values = list(daily_data.values())
    max_val = max(values) if values else 1
    min_val = min(values) if values else 0

    # Fill in missing dates with None
    current = min_date
    full_calendar = {}
    while current <= max_date:
        date_str = current.strftime('%Y-%m-%d')
        full_calendar[date_str] = daily_data.get(date_str)
        current += timedelta(days=1)

    months = sorted(set(d[:7] for d in full_calendar))

    def intensity_class(val, max_v):
        if val is None:
            return 'empty'
        ratio = val / max_v
        if ratio == 0:
            return 'empty'
        if ratio < 0.25:
            return 'level-1'
        elif ratio < 0.5:
            return 'level-2'
        elif ratio < 0.75:
            return 'level-3'
        else:
            return 'level-4'

    months_html = ''
    for month in months:
        month_dates = sorted(d for d in full_calendar if d.startswith(month))
        month_name = datetime.strptime(month + '-01', '%Y-%m-%d').strftime('%B %Y')

        first_day = datetime.strptime(month_dates[0], '%Y-%m-%d')
        start_weekday = first_day.weekday()

        cells = []
        cells.append('<tr>' if start_weekday > 0 else '')
        for _ in range(start_weekday):
            cells.append('<td class="empty"></td>')
        cells.append('')

        for date_str in month_dates:
            val = full_calendar[date_str]
            day = int(date_str.split('-')[2])
            cls = intensity_class(val, max_val)
            title = f'{date_str}: Rp {val:,}' if val else date_str
            cells.append(f'<td class="{cls}" title="{title}">{day}</td>')

        while len(cells) % 7 != 0:
            cells.append('<td class="empty"></td>')
        cells.append('</tr>')

        weeks = []
        week = []
        for cell in cells:
            if cell.startswith('<tr>'):
                week = []
            elif cell.startswith('</tr>'):
                weeks.append('<tr>' + ''.join(week) + '</tr>')
                week = []
            else:
                week.append(cell)

        month_table = f'''
        <div class="month">
            <h3>{month_name}</h3>
            <table class="heatmap">
                <thead>
                    <tr>
                        <th>Sen</th><th>Sel</th><th>Rab</th><th>Kam</th>
                        <th>Jum</th><th>Sab</th><th>Min</th>
                    </tr>
                </thead>
                <tbody>
                    {''.join(weeks)}
                </tbody>
            </table>
        </div>'''

        months_html += month_table

    grand_total = sum(v for v in daily_data.values() if v)
    html = f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Calendar Heatmap — Penjualan Borma 2026</title>
<style>
    body {{ font-family: Arial, sans-serif; background: #f8f9fa; margin: 0; padding: 20px; }}
    .container {{ max-width: 900px; margin: 0 auto; }}
    h1 {{ color: #333; text-align: center; }}
    .summary {{ text-align: center; margin: 20px 0; color: #666; font-size: 14px; }}
    .month {{ background: white; border-radius: 8px; padding: 15px; margin-bottom: 20px;
              box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
    .month h3 {{ margin: 0 0 10px 0; color: #333; font-size: 16px; }}
    .heatmap {{ border-collapse: collapse; width: 100%; }}
    .heatmap th {{ font-size: 10px; color: #888; padding: 2px; font-weight: normal; }}
    .heatmap td {{ text-align: center; padding: 6px 4px; font-size: 11px;
                   border-radius: 3px; cursor: default; }}
    .heatmap td:hover {{ outline: 2px solid #333; }}
    td.empty {{ background: transparent; }}
    td.level-1 {{ background: #ebedf0; color: #666; }}
    td.level-2 {{ background: #7bc96f; color: white; }}
    td.level-3 {{ background: #239a3b; color: white; }}
    td.level-4 {{ background: #196127; color: white; }}
    .legend {{ display: flex; justify-content: center; align-items: center;
               gap: 5px; margin: 20px 0; font-size: 12px; color: #666; }}
    .legend-box {{ width: 14px; height: 14px; border-radius: 3px; }}
    @media (max-width: 600px) {{
        .heatmap td {{ padding: 3px 1px; font-size: 9px; }}
        .month {{ padding: 10px; }}
    }}
</style>
</head>
<body>
<div class="container">
    <h1>📅 Calendar Heatmap — Penjualan Borma</h1>
    <p class="summary">
        {len(daily_data)} hari data &middot;
        Total: Rp {grand_total:,} &middot;
        Rata-rata: Rp {grand_total // max(len(daily_data), 1):,}/hari
    </p>
    {months_html}
    <div class="legend">
        <span>Rendah</span>
        <div class="legend-box" style="background:#ebedf0;"></div>
        <div class="legend-box" style="background:#7bc96f;"></div>
        <div class="legend-box" style="background:#239a3b;"></div>
        <div class="legend-box" style="background:#196127;"></div>
        <span>Tinggi</span>
    </div>
</div>
</body>
</html>'''

    path = os.path.join(OUTPUT_DIR, 'calendar_heatmap.html')
    with open(path, 'w') as f:
        f.write(html)
    print(f'Calendar heatmap saved: {path}')


def main():
    print('=== CALENDAR HEATMAP ===')
    daily_data = load_daily_revenue()
    print(f'  {len(daily_data)} hari data ditemukan')
    generate_calendar_html(daily_data)
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
