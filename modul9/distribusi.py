# distribusi.py - Praktikum 9: Distribusi Data dan Filter Dinamis
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - Distribusi", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()

# 1. Filter dinamis pada sidebar
st.sidebar.header("Filter Data")
semua_kategori = sorted(df["kategori"].unique())
semua_wilayah = sorted(df["wilayah"].unique())
kategori = st.sidebar.multiselect(
    "Kategori", semua_kategori, default=semua_kategori
)
wilayah = st.sidebar.multiselect(
    "Wilayah", semua_wilayah, default=semua_wilayah
)
tgl_min = df["tanggal"].min().date()
tgl_max = df["tanggal"].max().date()
rentang = st.sidebar.date_input(
    "Rentang tanggal",
    value=(tgl_min, tgl_max),
    min_value=tgl_min,
    max_value=tgl_max,
)
batas = st.sidebar.slider(
    "Rentang total (Rp)", 0, 1250000, (0, 1250000), step=50000
)
jumlah_bin = st.sidebar.slider("Jumlah kelompok histogram", 4, 12, 6)

# 2. Terapkan semua filter sekaligus
st.title("Distribusi Data Penjualan")
if len(rentang) != 2:
    st.info("Pilih tanggal awal dan tanggal akhir pada sidebar.")
    st.stop()

hasil = df[
    df["kategori"].isin(kategori)
    & df["wilayah"].isin(wilayah)
    & df["tanggal"].dt.date.between(rentang[0], rentang[1])
    & df["total"].between(batas[0], batas[1])
]
st.write(f"Data terpilih: **{len(hasil)}** dari {len(df)} transaksi.")
if hasil.empty:
    st.warning("Tidak ada data pada kombinasi filter ini.")
    st.stop()

# 3. Histogram nilai transaksi
st.header("Distribusi Nilai Transaksi", divider="blue")
cacah, tepi = np.histogram(hasil["total"], bins=jumlah_bin)
label = [
    f"{i + 1:02d}: {tepi[i] / 1e6:.2f}-{tepi[i + 1] / 1e6:.2f} jt"
    for i in range(len(cacah))
]
hist = pd.DataFrame({"rentang": label, "transaksi": cacah})
st.bar_chart(hist, x="rentang", y="transaksi")

# 4. Statistik deskriptif
st.header("Statistik Deskriptif", divider="blue")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Rata-rata", f"{hasil['total'].mean():,.0f}".replace(",", "."))
k2.metric("Median", f"{hasil['total'].median():,.0f}".replace(",", "."))
k3.metric("Simpangan baku", f"{hasil['total'].std():,.0f}".replace(",", "."))
k4.metric("Maksimum", f"{hasil['total'].max():,.0f}".replace(",", "."))

# 5. Sebaran per kategori
st.header("Sebaran per Kategori", divider="blue")
st.bar_chart(hasil["kategori"].value_counts())
