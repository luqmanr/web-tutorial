# SQL & NoSQL + Frontend (MSSQL, MongoDB, Streamlit, HTML/Bootstrap)

## Flow

```
docker compose up -d  ─→ MSSQL (1433) + MongoDB (27017)
    │
    ├── 00_setup_mssql.py      ─→ seed data ke MSSQL + export ke SQLite
    │
    ├── 01_setup_mongodb.py     ─→ copy data dari MSSQL ke MongoDB
    │
    ├── 06_etl_pipeline.py      ─→ Master DB → Reporting DB
    │       │
    │       ├── 02/08 Frontend (Streamlit)
    │       ├── 03 Frontend (Flask + Bootstrap)
    │       ├── 10 Racing Bar Chart 🏁
    │       ├── 13 Geo Map 🗺️
    │       ├── 14 Pareto Treemap 📊
    │       ├── 16 Calendar Heatmap 📅
    │       ├── 17 Sankey Diagram 🌊
    │       ├── 19 Forecasting 🔮
    │       ├── 20 PDF Report 📄
    │       ├── 21 Branch Leaderboard 🏆
    │       │
    │       └── Notifications:
    │           ├── 11 Telegram Bot 🤖
    │           ├── 18 Email Report 📬
    │           ├── 22 Slack Webhook 💬
    │           └── 23 WhatsApp Bot 📱
    │
    ├── 12 Anomaly Detection ⚠️  (Master DB langsung)
    │
    └── 15 Market Basket Analysis 🧮  (Master DB langsung)
```

## Setup

### 1. Jalankan Docker

```bash
docker compose up -d
```

| Container | Port | DB | User | Password |
|-----------|------|----|------|----------|
| `mssql_retail` | 1433 | `retail_db` | `sa` | `YourStrong!Password123` |
| `mongo_retail` | 27017 | `retail_db` | — | — |

### 2. Install Dependencies

```bash
pip install pyodbc pandas streamlit flask pymongo

# Bonus visualizations
pip install plotly folium bar_chart_race matplotlib
pip install weasyprint          # PDF report
pip install python-telegram-bot # Telegram bot (opsional)
```

> **Note pyodbc**: Di Linux perlu `sudo apt install unixodbc-dev`, di macOS `brew install unixodbc`.
> Driver ODBC 18: [Install dari Microsoft](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).

### 3. Setup MSSQL + Seed Data + Export ke SQLite

```bash
python 00_setup_mssql.py
```

Ini akan:
- Buat database `retail_db` di MSSQL
- Buat 9 tabel master + 5 reporting tables
- Seed data: 10 cabang, 12 kategori, 118 produk, 1000 pelanggan, ~10.800 transaksi
- Export reporting data ke `data/data_retail.db` (SQLite) — untuk frontend

### 4. Setup MongoDB (Opsional)

```bash
python 01_setup_mongodb.py
```

Copy data dari MSSQL ke MongoDB dengan struktur **embedded document**.
Menunjukkan perbedaan SQL (JOIN) vs NoSQL (1 dokumen sudah包含 semua data).

## Frontend

### Streamlit Dashboard

```bash
streamlit run 02_frontend_streamlit.py
```

4 tab: per Cabang, per Kategori, Metode Pembayaran, Top Produk.
Membaca dari **SQLite intermediary** (`data/data_retail.db`) — cepat, tanpa JOIN.

### HTML + Bootstrap (Flask)

```bash
python 03_frontend_html_bootstrap.py
# Buka: http://localhost:5000
```

4 halaman: Dashboard, Cabang (filter tanggal), Produk, Penjualan.
Juga membaca dari SQLite intermediary yang sama.

## Arsitektur

```
MSSQL (master data — normalized)
    │
    ├── 00_setup_mssql.py  (seed + reporting + export)
    │         │
    │         ▼
    │   SQLite intermediary (data/data_retail.db)
    │         │
    │         ├── Streamlit Dashboard (02, 08)
    │         ├── Flask + Bootstrap (03)
    │         └── Export data (09)
    │
    ├── 01_setup_mongodb.py  →  MongoDB (document model)
    │
    ├── 06_etl_pipeline.py   ─→  Reporting DB (data/reporting.db)
    │         │
    │         ├── 10 Racing Bar Chart 🏁
    │         ├── 13 Geo Map 🗺️
    │         ├── 14 Pareto Treemap 📊
    │         ├── 16 Calendar Heatmap 📅
    │         ├── 17 Sankey Diagram 🌊
    │         ├── 19 Forecasting 🔮
    │         ├── 20 PDF Report 📄
    │         ├── 21 Branch Leaderboard 🏆
    │         │
    │         └── Notifications:
    │             ├── 11 Telegram Bot
    │             ├── 18 Email Report
    │             ├── 22 Slack Webhook
    │             └── 23 WhatsApp Bot
    │
    ├── 12 Anomaly Detection ⚠️
    └── 15 Market Basket Analysis 🧮
```

## File Reference (lama)

File berikut masih ada tapi tidak dipakai di flow utama:
- `00_setup_postgresql.py` — Alternatif setup PostgreSQL
- `01-04_sql_*.py` — Latihan SQL dasar (jawaban di `answers/`)
- `05_nosql_mongodb.py` — MongoDB versi PostgreSQL
- `06_etl_pipeline.py` — ETL SQLite
- `07_scheduler.py` — Cronjob
- `08_streamlit_dashboard.py` — Streamlit versi SQLite langsung
- `09_export_data.py` — Export CSV/HTML

## Bonus: Fun Visualizations & Reports

### Unique Visualizations

| File | Deskripsi | Output |
|------|-----------|--------|
| `10_racing_bar_chart.py` | 🏁 Animated racing bar chart — top 10 produk berebut posisi #1 dari bulan ke bulan | `exports/racing_bar_chart.mp4` + `.html` |
| `13_geo_map.py` | 🗺️ Peta interaktif (Leaflet) — 10 cabang Borma di Jawa Barat + Banten | `exports/borma_sales_map.html` |
| `14_pareto_treemap.py` | 📊 Pareto 80/20 — treemap & sunburst: produk mana yang dominan? | `exports/pareto_treemap.html` + `pareto_sunburst.html` |
| `15_market_basket.py` | 🧮 Market Basket Analysis — "orang yang beli X juga beli Y" (SQL self-join) | Console |
| `16_calendar_heatmap.py` | 📅 Calendar heatmap — GitHub-style contribution graph untuk penjualan | `exports/calendar_heatmap.html` |
| `17_sankey_diagram.py` | 🌊 Sankey diagram — alur pendapatan: Cabang → Kategori → Produk | `exports/sankey_diagram.html` |

### Daily / Weekly / Monthly Reports

| File | Deskripsi | Cara Pakai |
|------|-----------|------------|
| `11_telegram_bot.py` | 🤖 Kirim laporan harian ke Telegram | Set `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` |
| `18_email_report.py` | 📬 Kirim laporan harian via SMTP email | Set `SMTP_HOST`, `SMTP_USER`, `SMTP_PASS`, `REPORT_TO` |
| `19_forecasting.py` | 🔮 Prediksi penjualan 7 hari (MA + Linear Regression) | `exports/forecast_chart.png` + `forecast_report.html` |
| `20_pdf_report.py` | 📄 Generate laporan PDF (WeasyPrint) | `exports/laporan_penjualan.pdf` |
| `21_branch_leaderboard.py` | 🏆 Leaderboard cabang dengan bar chart + confetti (Streamlit & CLI) | CLI atau `streamlit run 21_branch_leaderboard.py` |
| `22_slack_webhook.py` | 💬 Post laporan harian ke Slack channel | Set `SLACK_WEBHOOK_URL` |
| `23_whatsapp_bot.py` | 📱 Kirim laporan via WhatsApp (Twilio / fallback TXT) | Set `TWILIO_SID`, `TWILIO_TOKEN`, `WHATSAPP_TO` |

### Anomaly Detection & ETL

| File | Deskripsi | Output |
|------|-----------|--------|
| `12_anomaly_detection.py` | ⚠️ Deteksi hari dengan penjualan tidak wajar (rolling avg ± 2σ) | Console |

### Jalankan Semua Bonus Sekaligus

```bash
# ETL dulu
python 06_etl_pipeline.py

# Visualizations
python 10_racing_bar_chart.py
python 13_geo_map.py
python 14_pareto_treemap.py
python 15_market_basket.py
python 16_calendar_heatmap.py
python 17_sankey_diagram.py

# Reports
python 12_anomaly_detection.py
python 19_forecasting.py
python 20_pdf_report.py
python 21_branch_leaderboard.py

# Notifications (set environment variables first)
python 11_telegram_bot.py
python 18_email_report.py
python 22_slack_webhook.py
python 23_whatsapp_bot.py

# Streamlit bonus
streamlit run 21_branch_leaderboard.py streamlit
```
