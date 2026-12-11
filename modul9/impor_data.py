# impor_data.py - Praktikum 9: Import CSV dan Excel
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - Import Data", layout="wide")
st.title("Import Data CSV dan Excel")


# 1. Membaca berkas dari disk; hasilnya disimpan di cache
@st.cache_data
def muat_csv(path):
    df = pd.read_csv(path, parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_csv("data/penjualan.csv")
st.subheader("Data dari Berkas CSV")
st.write(f"Jumlah baris: **{df.shape[0]}**, jumlah kolom: **{df.shape[1]}**")
st.dataframe(df.head(10), hide_index=True)

# 2. Informasi struktur data
st.subheader("Tipe Data dan Statistik")
kol1, kol2 = st.columns(2)
kol1.write("Tipe data tiap kolom:")
kol1.dataframe(df.dtypes.astype(str).rename("tipe"))
kol2.write("Ringkasan statistik:")
kol2.dataframe(df[["jumlah", "harga_satuan", "total"]].describe())

# 3. Unggah berkas CSV atau Excel
st.subheader("Unggah Berkas Sendiri")
berkas = st.file_uploader("Pilih berkas CSV atau Excel", type=["csv", "xlsx"])
if berkas is not None:
    if berkas.name.endswith(".csv"):
        data_unggah = pd.read_csv(berkas)
    else:
        data_unggah = pd.read_excel(berkas)
    st.success(f"Berkas {berkas.name} dibaca: {len(data_unggah)} baris.")
    st.dataframe(data_unggah.head(10), hide_index=True)
else:
    st.info("Belum ada berkas yang diunggah.")
