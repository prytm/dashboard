import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Konfigurasi Halaman
st.set_page_config(page_title="Dashboard Ganti Chart", layout="wide")

# 2. Membuat Data Dummy
@st.cache_data
def load_data():
    # Membuat data acak untuk contoh
    np.random.seed(42)
    bulan = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des']
    data = {
        'Bulan': bulan,
        'Penjualan': np.random.randint(100, 500, size=12),
        'Profit': np.random.randint(20, 150, size=12),
        'Pengunjung': np.random.randint(1000, 5000, size=12),
        'Kategori': np.random.choice(['Elektronik', 'Fashion', 'F&B'], size=12)
    }
    return pd.DataFrame(data)

df = load_data()

# 3. Sidebar untuk Kontrol (Input User)
st.sidebar.header("Pengaturan Grafik")

# Pilihan Tipe Chart
tipe_chart = st.sidebar.radio(
    "Pilih Bentuk Chart:",
    ("Bar Chart", "Line Chart", "Area Chart", "Scatter Plot", "Pie Chart")
)

st.sidebar.markdown("---")

# Pilihan Data Sumbu (Kecuali Pie Chart punya logika sedikit beda)
if tipe_chart != "Pie Chart":
    x_axis = st.sidebar.selectbox("Pilih Sumbu X (Horizontal)", df.columns, index=0) # Default 'Bulan'
    y_axis = st.sidebar.selectbox("Pilih Sumbu Y (Vertikal)", ['Penjualan', 'Profit', 'Pengunjung'], index=0)
    
    # Opsi Warna berdasarkan kategori
    pakai_warna = st.sidebar.checkbox("Beri Warna Berdasarkan Kategori?")
    color_col = 'Kategori' if pakai_warna else None
else:
    # Pengaturan khusus Pie Chart
    values_col = st.sidebar.selectbox("Pilih Nilai (Values)", ['Penjualan', 'Profit', 'Pengunjung'])
    names_col = st.sidebar.selectbox("Pilih Label (Names)", ['Bulan', 'Kategori'])

# 4. Bagian Utama (Main Content)
st.title("📊 Dashboard Analisis Data Dinamis")
st.write("Ubah bentuk grafik dengan panel di sebelah kiri.")

# Kolom Layout (Kiri: Chart, Kanan: Tabel Data)
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"Tampilan: {tipe_chart}")
    
    # Logika Pembuatan Chart
    if tipe_chart == "Bar Chart":
        fig = px.bar(df, x=x_axis, y=y_axis, color=color_col, title=f"{y_axis} per {x_axis}", template="plotly_white")
        
    elif tipe_chart == "Line Chart":
        fig = px.line(df, x=x_axis, y=y_axis, color=color_col, markers=True, title=f"Tren {y_axis}", template="plotly_white")
        
    elif tipe_chart == "Area Chart":
        fig = px.area(df, x=x_axis, y=y_axis, color=color_col, title=f"Area {y_axis}", template="plotly_white")
        
    elif tipe_chart == "Scatter Plot":
        fig = px.scatter(df, x=x_axis, y=y_axis, color=color_col, size='Profit', title=f"Sebaran {x_axis} vs {y_axis}", template="plotly_white")
        
    elif tipe_chart == "Pie Chart":
        fig = px.pie(df, values=values_col, names=names_col, title=f"Proporsi {values_col} berdasarkan {names_col}")

    # Menampilkan Chart
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Data Sumber")
    st.dataframe(df, use_container_width=True)
    
    # Menampilkan statistik sederhana
    st.markdown("### Statistik Ringkas")
    if tipe_chart != "Pie Chart":
        total = df[y_axis].sum()
        rata_rata = df[y_axis].mean()
        st.metric(label=f"Total {y_axis}", value=f"{total:,}")
        st.metric(label=f"Rata-rata {y_axis}", value=f"{rata_rata:.2f}")
