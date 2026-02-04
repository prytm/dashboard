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
    pakai_warna =
