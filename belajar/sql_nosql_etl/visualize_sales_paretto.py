import os
import sqlite3
import pandas as pd
import plotly.express as px

# --- KONFIGURASI JALUR DATABASE ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'data', 'data_retail.db')

def load_data_from_sqlite():
    """
    Fungsi untuk membaca data penjualan dari SQLite database.
    Jika database tidak ditemukan, fungsi ini akan menghasilkan data simulasi
    agar skrip tetap dapat berjalan dengan lancar dan menghasilkan visualisasi.
    """
    if os.path.exists(DB_PATH):
        print(f"Menggunakan database riil di: {DB_PATH}")
        conn = sqlite3.connect(DB_PATH)
        
        # Query untuk mengambil data total pendapatan berdasarkan Kategori dan Nama Produk
        query = """
            SELECT 
                c.name AS category_name,
                p.name AS product_name,
                SUM(si.subtotal) AS total_revenue
            FROM sales_items si
            JOIN products p ON si.product_id = p.id
            JOIN categories c ON p.category_id = c.id
            GROUP BY c.name, p.name
            ORDER BY total_revenue DESC
        """
        try:
            df = pd.read_sql_query(query, conn)
            conn.close()
            return df, False
        except Exception as e:
            print(f"Gagal membaca database riil: {e}. Mengalihkan ke data simulasi...")
            conn.close()
            
    # --- DATA SIMULASI CADANGAN ---
    # Jika database belum di-generate, buat data tiruan yang persis seperti data Borma
    print("Database tidak ditemukan atau kosong. Menggunakan data simulasi Borma...")
    simulated_data = [
        # Pembersih Rumah
        ('Pembersih Rumah', 'Pemutih Bayclin', 127526400),
        ('Pembersih Rumah', 'Deterjen Rinso 900gr', 121034400),
        ('Pembersih Rumah', 'Spons Cuci Piring', 117480300),
        ('Pembersih Rumah', 'Sabun Cuci Piring Sunlight', 115473700),
        ('Pembersih Rumah', 'Sapu Lidi', 98893200),
        ('Pembersih Rumah', 'Kain Pel Microtex', 87510400),
        ('Pembersih Rumah', 'Pembersih Lantai So Klin', 103139200),
        ('Pembersih Rumah', 'Lap Ember', 69019700),
        ('Pembersih Rumah', 'Sikat WC', 55462400),
        
        # Makanan Ringan
        ('Makanan Ringan', 'Roma Biskuit Kelapa', 119617200),
        ('Makanan Ringan', 'Kacang Garuda', 115989000),
        ('Makanan Ringan', 'Qtela Singkong Balado', 100888400),
        ('Makanan Ringan', 'Cheetos Jagung Bakar', 117094200),
        ('Makanan Ringan', 'Lays Rumput Laut', 101683200),
        ('Makanan Ringan', 'Doritos Keju', 64648800),
        ('Makanan Ringan', 'Tango Wafer Coklat', 56102000),
        
        # Roti & Kue
        ('Roti & Kue', 'Roma Biskuit Susu', 133120000),
        ('Roti & Kue', 'Nissin Wafer Coklat', 118284000),
        ('Roti & Kue', 'Superman Keju', 106707300),
        ('Roti & Kue', 'Biskuat Marie', 87862600),
        
        # Minuman
        ('Minuman', 'Floridina Mangga', 123936000),
        ('Minuman', 'Ultra Milk Coklat 250ml', 75442200),
        ('Minuman', 'Sprite 390ml', 75401100),
        ('Minuman', 'Ale-Ale Leci', 73839600),
        ('Minuman', 'Teh Botol Sosro 500ml', 70132200),
        ('Minuman', 'Aqua 1500ml', 80256000),
        ('Minuman', 'Pocari Sweat 500ml', 70344600),
        
        # Perlengkapan Bayi
        ('Perlengkapan Bayi', 'Popok Merries M', 132611200),
        ('Perlengkapan Bayi', 'Gunting Kuku Bayi', 84892500),
        ('Perlengkapan Bayi', 'Shampoo Bayi', 57575700),
        ('Perlengkapan Bayi', 'Popok Makuku XL', 48263100),
        ('Perlengkapan Bayi', 'Sabun Mandi Bayi', 127563000),
        ('Perlengkapan Bayi', 'Dodot Bayi', 53414400),
        
        # Susu & Olahan Susu
        ('Susu & Olahan Susu', 'Indomilk UHT Coklat 1L', 134422000),
        ('Susu & Olahan Susu', 'Ultra Milk Full Cream 1L', 125132200),
        ('Susu & Olahan Susu', 'Dancow Fortigro', 102283200),
        ('Susu & Olahan Susu', 'Bear Brand', 90288800),
        ('Susu & Olahan Susu', 'Milku Coklat', 53052200),
        ('Susu & Olahan Susu', 'Yogurt Cimory Stroberi', 118287500),
        
        # Makanan & Perlengkapan Hewan
        ('Makanan & Perlengkapan Hewan', 'Cat Food Royal Canin', 127072800),
        ('Makanan & Perlengkapan Hewan', 'Vitamin Ikan', 112945500),
        ('Makanan & Perlengkapan Hewan', 'Tali Anjing', 93636000),
        ('Makanan & Perlengkapan Hewan', 'Mainan Kucing', 92407500),
        ('Makanan & Perlengkapan Hewan', 'Mangkok Hewan', 95236000),
        
        # Perawatan Diri
        ('Perawatan Diri', 'Sikat Gigi Pepsodent', 115025000),
        ('Perawatan Diri', 'Pasta Gigi Pepsodent', 115883100),
        ('Perawatan Diri', 'Sabun Nuvo', 111126400),
        
        # Bumbu & Saus
        ('Bumbu & Saus', 'Garam Dolphin 250gr', 102255000),
        ('Bumbu & Saus', 'Gula Pasir Gulaku 1kg', 91284500),
        ('Bumbu & Saus', 'Kecap Bango 520ml', 75401100),
        ('Bumbu & Saus', 'Saus Tomat ABC', 70132200),
        
        # Alat Tulis
        ('Alat Tulis', 'Pensil 2B Faber Castell', 105702000),
        ('Alat Tulis', 'Pulpen Standard Joy', 75882500),
        ('Alat Tulis', 'Spidol Whiteboard', 45132200),
        ('Alat Tulis', 'Crayon 12 Warna', 82450400),
        ('Alat Tulis', 'Gunting Joy', 42374400),
        
        # Beras & Sembako
        ('Beras & Sembako', 'Mie Indomie Goreng', 103434100),
        ('Beras & Sembako', 'Sarden ABC Pedas', 103021900),
        ('Beras & Sembako', 'Bihun Jagung', 91287500),
        ('Beras & Sembako', 'Minyak Kita 2L', 81287500),
        ('Beras & Sembako', 'Telur Ayam 1kg', 83824800),
        ('Beras & Sembako', 'Mie Sedaap Goreng', 51287500),
        
        # Produk Beku
        ('Produk Beku', 'Bakso Curah 1kg', 106443900),
        ('Produk Beku', 'Sosis So Nice 250gr', 45287500),
        ('Produk Beku', 'Dimsum Kencana', 37000000),
        ('Produk Beku', 'Nugget Fiesta 500gr', 84592400)
    ]
    df = pd.DataFrame(simulated_data, columns=['category_name', 'product_name', 'total_revenue'])
    return df, True

def generate_treemap():
    df, is_mock = load_data_from_sqlite()
    
    # --- MEMBUAT VISUALISASI TREEMAP DENGAN PLOTLY ---
    # `path` mendefinisikan hierarki: Root (Borma) -> Kategori -> Nama Produk
    # `values` menentukan luas ukuran kotak berdasarkan total_revenue
    # `color` memetakan warna kotak berdasarkan total_revenue
    fig = px.treemap(
        df,
        path=[px.Constant("Borma"), 'category_name', 'product_name'],
        values='total_revenue',
        color='total_revenue',
        color_continuous_scale='RdYlGn',  # Skala warna Merah (rendah) -> Kuning -> Hijau (tinggi)
        range_color=[5000000, 45000000] if is_mock else None  # Rentang warna disesuaikan dengan contoh gambar
    )
    
    # --- KUSTOMISASI LABEL DAN TAMPILAN ---
    # `texttemplate` mengatur format teks di dalam kotak:
    # Line 1: Nama Item (%{label})
    # Line 2: Pendapatan terformat (%{value:,.0f})
    # Line 3: Persentase terhadap total keseluruhan pendapatan toko (%{percentRoot:.0%})
    fig.update_traces(
        texttemplate="<b>%{label}</b><br>%{value:,.0f}<br>%{percentRoot:.0%}",
        textposition="middle center",
        hovertemplate="<b>%{label}</b><br>Total Pendapatan: Rp %{value:,.0f}<br>Kontribusi Toko: %{percentRoot:.2%}<br>Kontribusi Kategori: %{percentParent:.2%}"
    )
    
    # --- PENYESUAIAN DESAIN DAN LAYOUT ---
    fig.update_layout(
        title={
            'text': "<b>Visualisasi Kontribusi Pendapatan - Borma Retail</b>",
            'y': 0.96,
            'x': 0.02,
            'xanchor': 'left',
            'yanchor': 'top',
            'font': {'size': 22, 'color': '#1e293b'}
        },
        margin=dict(t=80, l=15, r=15, b=15),
        font=dict(family="Segoe UI, Tahoma, Geneva, Verdana, sans-serif", size=11),
        paper_bgcolor="#f8fafc",  # Latar belakang abu-abu terang premium
        
        # Mengatur format ribuan menggunakan titik (Standar Indonesia) dan desimal koma
        separators=',.', 
        
        # Konfigurasi Bar Warna Legend (total_revenue)
        coloraxis_colorbar=dict(
            title="<b>total_revenue</b>",
            thicknessmode="pixels", thickness=25,
            lenmode="fraction", len=0.85,
            yanchor="middle", y=0.5,
            ticks="outside",
            tickformat="~s",  # Menggunakan notasi ringkas (misal: 40M, 30M)
            outlinewidth=0
        )
    )
    
    # --- EXPORT KE INTERACTIVE HTML ---
    output_html = "borma_treemap.html"
    fig.write_html(output_html)
    print(f"\n[SUKSES] Visualisasi interaktif berhasil disimpan di: '{output_html}'")
    print("Silakan buka file tersebut di browser Anda untuk melihat hasilnya.")
    
    # Tampilkan secara langsung jika berjalan di lingkungan Jupyter/Notebook
    # fig.show()

if __name__ == '__main__':
    generate_treemap()