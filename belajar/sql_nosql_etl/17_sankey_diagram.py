"""
Sankey Diagram — alur pendapatan: Cabang → Kategori → Produk.

Visualisasi aliran uang dari cabang, melalui kategori, ke produk.
Lebar aliran = besarnya pendapatan.

Cara pakai:
    python 17_sankey_diagram.py
    # Output: exports/sankey_diagram.html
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

    monthly_branch = pd.read_sql_query('''
        SELECT year_month, branch_name, total_sales
        FROM monthly_sales_summary
        ORDER BY year_month
    ''', conn)

    top_products = pd.read_sql_query('''
        SELECT month, product_name, category_name, total_revenue
        FROM top_products
        WHERE rank <= 5
    ''', conn)

    conn.close()
    return monthly_branch, top_products


def create_sankey(branch_df, product_df):
    try:
        import plotly.graph_objects as go
    except ImportError:
        print('Install plotly: pip install plotly')
        return

    branch_totals = branch_df.groupby('branch_name')['total_sales'].sum()
    cat_prod = product_df.groupby(['category_name', 'product_name'])['total_revenue'].sum().reset_index()

    cat_totals = cat_prod.groupby('category_name')['total_revenue'].sum()

    branch_cat = {}
    for branch in branch_totals.index:
        branch_cat[branch] = {}
        for cat in cat_totals.index:
            branch_cat[branch][cat] = branch_totals[branch] * (cat_totals[cat] / cat_totals.sum())

    labels = []
    label_set = set()

    def add_label(name):
        if name not in label_set:
            label_set.add(name)
            labels.append(name)
        return labels.index(name)

    sources, targets, values = [], [], []

    for branch, total in branch_totals.items():
        src = add_label(branch)
        for cat, val in branch_cat[branch].items():
            tgt = add_label(cat)
            sources.append(src)
            targets.append(tgt)
            values.append(val)

    top_cat_prod = cat_prod.groupby('category_name').head(3)
    for _, row in top_cat_prod.iterrows():
        cat = row['category_name']
        prod = row['product_name']
        val = row['total_revenue']
        src = add_label(cat)
        tgt = add_label(prod)
        sources.append(src)
        targets.append(tgt)
        values.append(val)

    branch_color = '#636efa'
    cat_colors = ['#ef553b', '#00cc96', '#ab63fa', '#ffa15a', '#19d3f3',
                  '#e763fa', '#fecb52', '#636efa', '#ff6692', '#b6e880']
    prod_color = '#c8d6e5'

    node_colors = []
    for label in labels:
        if label in branch_totals.index:
            node_colors.append(branch_color)
        elif label in cat_totals.index:
            idx = list(cat_totals.index).index(label)
            node_colors.append(cat_colors[idx % len(cat_colors)])
        else:
            node_colors.append(prod_color)

    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15,
            thickness=20,
            line=dict(color='white', width=0.5),
            label=labels,
            color=node_colors,
            hovertemplate='%{label}<br>Total: Rp %{value:,}<extra></extra>'
        ),
        link=dict(
            source=sources,
            target=targets,
            value=values,
            hovertemplate='Rp %{value:,.0f}<extra></extra>'
        )
    )])

    fig.update_layout(
        title='Sankey Diagram — Alur Pendapatan Borma<br><sub>Cabang → Kategori → Produk</sub>',
        font_size=11,
        height=500,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    path = os.path.join(OUTPUT_DIR, 'sankey_diagram.html')
    fig.write_html(path)
    print(f'Sankey diagram saved: {path}')


def main():
    print('=== SANKEY DIAGRAM ===')
    branch_data, product_data = load_data()
    print(f'  {len(branch_data)} baris data cabang')
    print(f'  {len(product_data)} baris data produk')
    create_sankey(branch_data, product_data)
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
