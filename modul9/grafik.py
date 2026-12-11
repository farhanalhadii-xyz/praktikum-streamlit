# grafik.py - Praktikum 9: Grafik Batang dan Grafik Garis
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - Grafik", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()
st.title("Visualisasi: Grafik Batang dan Garis")

# 1. Grafik batang: omzet per kelompok
st.header("1. Grafik Batang", divider="blue")
dasar = st.selectbox("Omzet per", ["kategori", "wilayah", "produk"])
omzet = df.groupby(dasar, as_index=False)["total"].sum()
st.bar_chart(omzet, x=dasar, y="total")

# Batang dengan warna: omzet per kategori dipecah per wilayah
st.subheader("Omzet per Kategori, Dipecah per Wilayah")
silang = df.groupby(["kategori", "wilayah"], as_index=False)["total"].sum()
st.bar_chart(silang, x="kategori", y="total", color="wilayah")

# 2. Grafik garis: tren omzet berdasarkan periode
st.header("2. Grafik Garis", divider="blue")
periode = st.selectbox("Periode", ["Mingguan", "Bulanan"], index=1)
aturan = {"Mingguan": "W", "Bulanan": "MS"}[periode]
pecah = st.checkbox("Pecah per kategori")

indeks = df.set_index("tanggal")
if pecah:
    tren = (
        indeks.groupby("kategori")["total"]
        .resample(aturan)
        .sum()
        .unstack(0)
        .fillna(0)
    )
else:
    tren = indeks["total"].resample(aturan).sum().rename("omzet")
st.line_chart(tren)
with st.expander("Lihat tabel data tren"):
    st.dataframe(tren)
