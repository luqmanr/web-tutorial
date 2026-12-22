"""
Geo Map — peta penjualan per cabang Borma menggunakan Folium.

Plot 10 cabang Borma di Jawa Barat + Banten dengan:
  - Circle marker: ukuran = total penjualan
  - Warna: gradien hijau-kuning-merah
  - Popup: nama cabang + total penjualan

Cara pakai:
    python 13_geo_map.py
    # Output: exports/borma_sales_map.html (buka di browser)
"""

import os
import sqlite3
import json

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTING_DB = os.path.join(BASE, 'data/reporting.db')
OUTPUT_DIR = os.path.join(BASE, 'exports')
os.makedirs(OUTPUT_DIR, exist_ok=True)

BRANCH_COORDS = {
    'Borma Dago': (-6.8956, 107.6105),
    'Borma Dakota': (-6.8853, 107.6172),
    'Borma Setiabudi': (-6.8555, 107.5905),
    'Borma Cimahi': (-6.8723, 107.5429),
    'Borma Bogor': (-6.5950, 106.8166),
    'Borma Bekasi': (-6.2349, 106.9896),
    'Borma Tangerang': (-6.1781, 106.6300),
    'Borma Depok': (-6.3948, 106.8229),
    'Borma Cirebon': (-6.7320, 108.5523),
    'Borma Sukabumi': (-6.9175, 106.9274),
}


def load_branch_sales():
    conn = sqlite3.connect(REPORTING_DB)
    rows = conn.execute('''
        SELECT branch_name, SUM(total_sales) as total,
               SUM(total_qty) as tx_count
        FROM monthly_sales_summary
        GROUP BY branch_name
        ORDER BY total DESC
    ''').fetchall()
    conn.close()
    return rows


def build_map_data(branch_sales):
    max_sales = max(r[1] for r in branch_sales) if branch_sales else 1
    data = []
    for row in branch_sales:
        name, total, txs = row
        if name in BRANCH_COORDS:
            lat, lng = BRANCH_COORDS[name]
            radius = max(10, (total / max_sales) * 50)
            green = int(255 * (total / max_sales))
            red = 255 - green
            color = f'#{red:02x}{green:02x}00'
            data.append({
                'name': name,
                'lat': lat,
                'lng': lng,
                'total': total,
                'txs': txs,
                'radius': radius,
                'color': color,
            })
    return data


def generate_map_html(data):
    center_lat = sum(d['lat'] for d in data) / len(data)
    center_lng = sum(d['lng'] for d in data) / len(data)

    markers_js = []
    for d in data:
        m = f'''
        L.circleMarker([{d['lat']}, {d['lng']}], {{
            radius: {d['radius']},
            color: '{d['color']}',
            fillColor: '{d['color']}',
            fillOpacity: 0.7,
            weight: 1
        }}).addTo(map)
        .bindPopup(`
            <b>{d['name']}</b><br>
            Penjualan: Rp {d['total']:,}<br>
            Transaksi: {d['txs']:,}
        `);'''
        markers_js.append(m)

    html = f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Peta Penjualan Borma</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9/dist/leaflet.js"></script>
<style>
    body {{ margin: 0; padding: 0; }}
    #map {{ width: 100vw; height: 100vh; }}
    .info {{
        padding: 6px 10px;
        background: white;
        border-radius: 5px;
        box-shadow: 0 1px 5px rgba(0,0,0,0.2);
        font: 14px Arial;
    }}
    .legend {{
        line-height: 18px;
        color: #555;
        padding: 6px 10px;
        background: white;
        border-radius: 5px;
        box-shadow: 0 1px 5px rgba(0,0,0,0.2);
    }}
    .legend i {{
        width: 18px;
        height: 18px;
        float: left;
        margin-right: 8px;
        opacity: 0.7;
    }}
</style>
</head>
<body>
<div id="map"></div>
<script>
    var map = L.map('map').setView([{center_lat}, {center_lng}], 10);

    L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
        attribution: '&copy; OpenStreetMap'
    }}).addTo(map);

    {''.join(markers_js)}

    var legend = L.control({{position: 'bottomright'}});
    legend.onAdd = function(map) {{
        var div = L.DomUtil.create('div', 'legend');
        div.innerHTML = '<b>Penjualan per Cabang</b><br><br>' +
            '<i style="background:#00ff00;"></i> Rendah<br>' +
            '<i style="background:#80ff00;"></i> Sedang<br>' +
            '<i style="background:#ff8000;"></i> Tinggi<br>' +
            '<i style="background:#ff0000;"></i> Tertinggi';
        return div;
    }};
    legend.addTo(map);
</script>
</body>
</html>'''

    return html


def main():
    print('=== GEO MAP ===')
    branch_sales = load_branch_sales()
    print(f'  {len(branch_sales)} cabang ditemukan')

    map_data = build_map_data(branch_sales)
    print(f'  {len(map_data)} cabang dengan koordinat')

    html = generate_map_html(map_data)
    output_path = os.path.join(OUTPUT_DIR, 'borma_sales_map.html')
    with open(output_path, 'w') as f:
        f.write(html)

    print(f'  Peta disimpan: {output_path}')
    print('  Buka di browser untuk melihat.')
    print('=== SELESAI ===')


if __name__ == '__main__':
    main()
