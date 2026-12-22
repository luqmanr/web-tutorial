"""
Pareto Treemap — analisis 80/20 dengan Plotly Treemap & Sunburst.

Menjawab pertanyaan: "20% produk apa yang menyumbang 80% pendapatan?"

Cara pakai:
    python 14_pareto_treemap.py
    # Output: exports/pareto_treemap.html + exports/pareto_sunburst.html
"""

import os
import sqlite3
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
OUTPUT_DIR = os.path.join(BASE, 'exports')
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data():
    conn = sqlite3.connect(REPORTING_DB)
    df = pd.read_sql_query('''
        SELECT month, product_name, category_name, total_revenue, qty_sold
        FROM top_products
        ORDER BY month DESC, total_revenue DESC
    ''', conn)
    conn.close()
    return df


def pareto_analysis(df):
    total = df['total_revenue'].sum()
    df_sorted = df.sort_values('total_revenue', ascending=False).reset_index(drop=True)
    df_sorted['cum_pct'] = df_sorted['total_revenue'].cumsum() / total * 100
    df_sorted['pareto_80'] = df_sorted['cum_pct'] <= 80

    top_20_count = int(len(df_sorted) * 0.2) or 1
    top_20_revenue = df_sorted.head(top_20_count)['total_revenue'].sum()
    top_20_pct = top_20_revenue / total * 100

    return df_sorted, top_20_count, top_20_pct, total


def create_treemap(df):
    try:
        import plotly.express as px
    except ImportError:
        print('Install plotly: pip install plotly')
        return

    fig = px.treemap(
        df,
        path=[px.Constant('Borma'), 'category_name', 'product_name'],
        values='total_revenue',
        color='total_revenue',
        color_continuous_scale='RdYlGn',
        title='Pareto Treemap — Produk Borma 2026',
        hover_data={'qty_sold': True, 'total_revenue': ':,'},
    )
    fig.update_traces(
        textinfo='label+value+percent root',
        textfont_size=11,
        hovertemplate=(
            '<b>%{label}</b><br>'
            'Revenue: Rp %{value:,.0f}<br>'
            'Qty: %{customdata[0]:,}<br>'
            '%{percentRoot:.1%} dari total'
        )
    )
    fig.update_layout(margin=dict(t=50, l=25, r=25, b=25))

    path = os.path.join(OUTPUT_DIR, 'pareto_treemap.html')
    fig.write_html(path)
    print(f'Treemap saved: {path}')


def create_sunburst(df):
    try:
        import plotly.express as px
    except ImportError:
        return

    fig = px.sunburst(
        df,
        path=['category_name', 'product_name'],
        values='total_revenue',
        color='total_revenue',
        color_continuous_scale='RdYlGn',
        title='Sunburst — Pendapatan per Kategori & Produk',
    )
    fig.update_traces(
        textinfo='label+percent root',
        hovertemplate='<b>%{label}</b><br>Revenue: Rp %{value:,.0f}<br>%{percentRoot:.1%}'
    )
    fig.update_layout(margin=dict(t=50, l=25, r=25, b=25))

    path = os.path.join(OUTPUT_DIR, 'pareto_sunburst.html')
    fig.write_html(path)
    print(f'Sunburst saved: {path}')


def main():
    print('=== PARETO TREEMAP ===')
    print('Menerapkan analisis 80/20...')
    df = load_data()
    print(f'  {len(df)} data produk ditemukan')

    df_pareto, top_20_count, top_20_pct, total = pareto_analysis(df)
    print(f'\n📊 ANALISIS PARETO:')
    print(f'  Total pendapatan: Rp {total:,}')
    print(f'  Top {top_20_count} produk (20% dari {len(df_pareto)} produk)')
    print(f'  menyumbang {top_20_pct:.1f}% dari total pendapatan')

    top_5 = df_pareto.head(5)
    print(f'\n🏆 Top 5 Produk:')
    for _, row in top_5.iterrows():
        print(f'  {row["product_name"]:<35} Rp {row["total_revenue"]:>10,}  ({row["cum_pct"]:.0f}%)')

    create_treemap(df)
    create_sunburst(df)
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
