"""
Branch Leaderboard — gamifikasi leaderboard cabang Borma.

Menampilkan peringkat cabang dengan confetti untuk juara 1.
Bisa dijalankan sebagai script CLI atau sebagai tab Streamlit.

CLI:
    python 21_branch_leaderboard.py

Streamlit:
    streamlit run 21_branch_leaderboard.py
"""

import os
import sqlite3
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')


def load_leaderboard():
    conn = sqlite3.connect(REPORTING_DB)
    rows = conn.execute('''
        SELECT branch_name, SUM(total_sales) as total,
               SUM(transaction_count) as tx_count
        FROM daily_sales_by_branch
        GROUP BY branch_name
        ORDER BY total DESC
    ''').fetchall()
    conn.close()
    return rows


def format_cli(rows):
    if not rows:
        return 'Tidak ada data.'

    total_all = sum(r[1] for r in rows)
    max_sales = rows[0][1]

    lines = ['=' * 60,
             '🏆 BRANCH LEADERBOARD — BORMA RETAIL',
             '=' * 60,
             f'{"RANK":<6} {"CABANG":<22} {"PENJUALAN":<20} {"BAR":<10} {"%":<8}',
             '-' * 66]

    medals = {1: '🥇', 2: '🥈', 3: '🥉'}
    for i, (name, total, txs) in enumerate(rows, 1):
        rank = medals.get(i, f'#{i:<2}')
        bar_len = int((total / max_sales) * 20)
        bar = '█' * bar_len + '░' * (20 - bar_len)
        pct = total / total_all * 100
        lines.append(f'{rank:<6} {name:<22} Rp {total:>12,} {bar:<10} {pct:>5.1f}%')

    lines.append('-' * 66)
    lines.append(f'{"TOTAL":<28} Rp {total_all:>12,} {"100%":>16}')
    lines.append('=' * 60)
    return '\n'.join(lines)


def run_streamlit():
    try:
        import streamlit as st
        import pandas as pd

        st.set_page_config(page_title='Branch Leaderboard', layout='wide')
        st.title('🏆 Branch Leaderboard')
        st.markdown('Peringkat cabang Borma berdasarkan total penjualan')

        rows = load_leaderboard()

        if not rows:
            st.warning('Tidak ada data. Jalankan ETL dulu: python 06_etl_pipeline.py')
            return

        df = pd.DataFrame(rows, columns=['Cabang', 'Total Penjualan', 'Transaksi'])
        df['Rata-rata'] = (df['Total Penjualan'] / df['Transaksi']).fillna(0).astype(int)
        df['Rank'] = range(1, len(df) + 1)

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            winner = df.iloc[0]
            st.markdown(f'## 🥇 {winner["Cabang"]}')
            st.markdown(f'### Rp {winner["Total Penjualan"]:,}')
            st.markdown(f'_{winner["Transaksi"]:,} transaksi_')
            st.balloons()

        col_rank, col_chart = st.columns(2)
        with col_rank:
            st.dataframe(
                df[['Rank', 'Cabang', 'Total Penjualan', 'Transaksi', 'Rata-rata']]
                .style.format({
                    'Total Penjualan': 'Rp {:,.0f}',
                    'Rata-rata': 'Rp {:,.0f}',
                }),
                use_container_width=True, hide_index=True
            )

        with col_chart:
            chart_df = df.set_index('Cabang')['Total Penjualan']
            colors = ['#ffd700'] + ['#c0c0c0'] + ['#cd7f32'] + ['#636efa'] * (len(df) - 3)
            st.bar_chart(chart_df)

        st.caption('🏅 Emas = Juara 1 | Perak = Juara 2 | Perunggu = Juara 3')

    except ImportError:
        print('Streamlit tidak terinstall. Jalankan sebagai CLI saja.')


def main():
    rows = load_leaderboard()
    if len(sys.argv) > 1 and sys.argv[1] == 'streamlit':
        run_streamlit()
    else:
        print(format_cli(rows))


if __name__ == '__main__':
    main()
