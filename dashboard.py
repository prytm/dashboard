import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go # Kita butuh ini untuk menumpuk garis MA

# 1. Konfigurasi Halaman
st.set_page_config(page_title="Dashboard + Moving Average", layout="wide")

# 2. Membuat Data Dummy
@st.cache_data
def load_data():
    np.random.seed(42)
    bulan = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des']
    # Kita buat dataframe dasar
    df = pd.DataFrame({
        'Bulan': bulan,
        'Penjualan': np.random.randint(100, 500, size=12),
        'Profit': np.random.randint(20, 150, size=12),
        'Pengunjung': np.random.randint(1000, 5000, size=12),
        'Kategori': np.random.choice(['Elektronik', 'Fashion', 'F&B'], size=12)
    })
    return df

df = load_data()

# 3. Sidebar untuk Kontrol
st.sidebar.header("Pengaturan Grafik")

# Pilihan Tipe Chart
tipe_chart = st.sidebar.radio(
    "Pilih Bentuk Chart:",
    ("Bar Chart", "Line Chart", "Area Chart", "Scatter Plot", "Pie Chart")
)

st.sidebar.markdown("---")

# Logic Pengaturan Sumbu & MA
if tipe_chart != "Pie Chart":
    x_axis = st.sidebar.selectbox("Pilih Sumbu X", df.columns, index=0)
    y_axis = st.sidebar.selectbox("Pilih Sumbu Y", ['Penjualan', 'Profit', 'Pengunjung'], index=0)
    
    # --- FITUR BARU: MOVING AVERAGE ---
    st.sidebar.markdown("### Analisis Tren (MA)")
    use_ma = st.sidebar.checkbox("Tampilkan Moving Average?")
    window_ma = 0
    
    if use_ma:
        window_ma = st.sidebar.slider("Rentang Window (Bulan):", min_value=2, max_value=5, value=3)
    
    st.sidebar.markdown("---")
    
    # Warna Kategori
    pakai_warna = st.sidebar.checkbox("Warna by Kategori?", value=False)
    color_col = 'Kategori' if pakai_warna else None
else:
    # Setting Pie Chart
    values_col = st.sidebar.selectbox("Pilih Nilai", ['Penjualan', 'Profit', 'Pengunjung'])
    names_col = st.sidebar.selectbox("Pilih Label", ['Bulan', 'Kategori'])
    use_ma = False # MA tidak berlaku untuk Pie Chart

# 4. Bagian Utama
st.title("📊 Dashboard + Fitur Moving Average")

# Hitung Moving Average jika diaktifkan
# Kita hitung MA berdasarkan data yang ada di df (kolom Y yang dipilih)
if use_ma and tipe_chart != "Pie Chart":
    col_ma_name = f"MA ({window_ma} bln)"
    # shift(0) agar tidak error, rolling mean standar
    df[col_ma_name] = df[y_axis].rolling(window=window_ma).mean()

# Layout
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader(f"Grafik: {tipe_chart}")
    
    # --- MEMBUAT BASE FIGURE ---
    if tipe_chart == "Bar Chart":
        fig = px.bar(df, x=x_axis, y=y_axis, color=color_col, title=f"{y_axis} per {x_axis}", template="plotly_white")
    elif tipe_chart == "Line Chart":
        fig = px.line(df, x=x_axis, y=y_axis, color=color_col, markers=True, title=f"Tren {y_axis}", template="plotly_white")
    elif tipe_chart == "Area Chart":
        fig = px.area(df, x=x_axis, y=y_axis, color=color_col, title=f"Area {y_axis}", template="plotly_white")
    elif tipe_chart == "Scatter Plot":
        fig = px.scatter(df, x=x_axis, y=y_axis, color=color_col, size='Profit', title=f"Sebaran {x_axis} vs {y_axis}", template="plotly_white")
    elif tipe_chart == "Pie Chart":
        fig = px.pie(df, values=values_col, names=names_col, title=f"Proporsi {values_col}")

    # --- MENAMBAHKAN GARIS MA (OVERLAY) ---
    # Kita hanya tambahkan MA jika user minta DAN chart-nya bukan Pie/Scatter (Scatter agak aneh dikasih garis urut waktu kecuali time series)
    if use_ma and tipe_chart in ["Bar Chart", "Line Chart", "Area Chart"]:
        fig.add_scatter(
            x=df[x_axis], 
            y=df[col_ma_name], 
            mode='lines+markers',
            name=f'Moving Avg ({window_ma})',
            line=dict(color='red', width=3, dash='dot') # Garis merah putus-putus
        )

    # Tampilkan Chart dengan Config agar Toolbar selalu muncul
    config = {'displayModeBar': True}
    st.plotly_chart(fig, use_container_width=True, config=config)

with col2:
    st.subheader("Data & Kalkulasi")
    
    # Tampilkan Dataframe (termasuk kolom MA baru jika ada)
    st.dataframe(df, use_container_width=True)
    
    if use_ma:
        st.info(f"💡 Kolom baru **MA ({window_ma} bln)** telah ditambahkan ke tabel (baris awal akan NaN karena belum cukup data).")
