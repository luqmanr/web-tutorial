"""
Racing Bar Chart — animated top 10 products over months.
Menggunakan matplotlib animation (tidak perlu bar_chart_race).

Cara pakai:
    python 10_racing_bar_chart.py
    # Output: exports/racing_bar_chart.mp4 + exports/racing_bar_chart.html
"""

import os
import sqlite3
import pandas as pd
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
OUTPUT_DIR = os.path.join(BASE, 'exports')
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data():
    conn = sqlite3.connect(REPORTING_DB)
    df = pd.read_sql_query('''
        SELECT month, product_name, total_revenue, rank, category_name
        FROM top_products
        ORDER BY month, rank
    ''', conn)
    conn.close()
    return df


def prepare_racing_data(df):
    top_n = 10
    df_top = df[df['rank'] <= top_n].copy()

    racing = df_top.pivot_table(
        index='month', columns='product_name',
        values='total_revenue', aggfunc='sum'
    ).fillna(0)

    for col in racing.columns:
        racing[col] = racing[col].astype(int)

    racing = racing.sort_index()
    return racing


def create_racing_chart(racing):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation
    from matplotlib.patches import FancyBboxPatch

    months = list(racing.index)
    products = list(racing.columns)
    n_frames = len(months)

    colors = plt.cm.Set2(np.linspace(0, 1, len(products)))
    color_map = {p: colors[i] for i, p in enumerate(products)}

    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor('#f5f5f5')

    def animate(i):
        ax.clear()
        month = months[i]
        values = racing.loc[month].sort_values(ascending=True)

        top10 = values.tail(10)
        bars = ax.barh(top10.index, top10.values,
                       color=[color_map[p] for p in top10.index],
                       edgecolor='white', height=0.7)

        for bar, val in zip(bars, top10.values):
            ax.text(val + 500000, bar.get_y() + bar.get_height() / 2,
                    f'Rp {val:,}', va='center', fontsize=9, fontweight='bold')

        ax.set_xlim(0, racing.values.max() * 1.2)
        ax.set_title(f'Top 10 Produk Borma — {month}',
                     fontsize=16, fontweight='bold', pad=15)
        ax.set_xlabel('Total Revenue (Rp)', fontsize=11)

        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)

        ax.tick_params(axis='y', labelsize=10)
        ax.xaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f'Rp {x:,.0f}')
        )

        ax.text(0.95, 0.95, month,
                transform=ax.transAxes, fontsize=24,
                fontweight='bold', ha='right', va='top',
                color='#cccccc')

        plt.tight_layout()

    anim = FuncAnimation(fig, animate, frames=n_frames,
                         interval=1500, repeat=True)

    mp4_path = os.path.join(OUTPUT_DIR, 'racing_bar_chart.mp4')
    html_path = os.path.join(OUTPUT_DIR, 'racing_bar_chart.html')

    anim.save(mp4_path, writer='ffmpeg', dpi=120)
    print(f'Video saved: {mp4_path}')

    with open(html_path, 'w') as f:
        f.write(f'''<!DOCTYPE html>
<html><head><title>Racing Bar Chart</title>
<meta charset="UTF-8">
<style>
body {{ background: #1a1a2e; display: flex; justify-content: center;
       align-items: center; min-height: 100vh; margin: 0; }}
video {{ max-width: 100%; border-radius: 12px; box-shadow: 0 10px 40px rgba(0,0,0,0.5); }}
</style></head>
<body>
<video controls autoplay loop>
  <source src="racing_bar_chart.mp4" type="video/mp4">
</video>
</body></html>''')
    print(f'HTML player saved: {html_path}')
    plt.close()


def main():
    print('=== RACING BAR CHART ===')
    df = load_data()
    print(f'  {len(df)} baris data ditemukan')

    racing = prepare_racing_data(df)
    print(f'  {racing.shape[0]} bulan, {racing.shape[1]} produk unik')
    print(f'  Bulan: {list(racing.index)}')

    create_racing_chart(racing)
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
