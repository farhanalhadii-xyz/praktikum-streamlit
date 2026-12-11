# olah_data.py - Praktikum 9: Filter, Pengurutan, dan Agregasi
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - Olah Data", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()
st.title("Pengolahan Data dengan Pandas")

# 1. Filter: kategori dan total minimum
st.header("1. Filter", divider="blue")
kategori = st.selectbox("Kategori", ["Semua"] + sorted(df["kategori"].unique()))
min_total = st.slider("Total minimum (Rp)", 0, 1250000, 0, step=50000)

hasil = df[df["total"] >= min_total]
if kategori != "Semua":
    hasil = hasil[hasil["kategori"] == kategori]
st.write(f"Baris tersisa: **{len(hasil)}** dari {len(df)}")

# 2. Pengurutan
st.header("2. Pengurutan", divider="blue")
kolom_urut = st.selectbox(
    "Urutkan berdasarkan", ["tanggal", "jumlah", "harga_satuan", "total"], index=3
)
menurun = st.checkbox("Urutan menurun", value=True)
terurut = hasil.sort_values(kolom_urut, ascending=not menurun)
st.dataframe(terurut.head(10), hide_index=True)

# 3. Agregasi dengan groupby
st.header("3. Agregasi", divider="blue")
dasar = st.selectbox("Kelompokkan berdasarkan", ["kategori", "wilayah", "produk"])
ringkas = (
    df.groupby(dasar)
    .agg(
        transaksi=("id_transaksi", "count"),
        unit=("jumlah", "sum"),
        omzet=("total", "sum"),
        rata_total=("total", "mean"),
    )
    .reset_index()
    .sort_values("omzet", ascending=False)
)
st.dataframe(ringkas, hide_index=True)
