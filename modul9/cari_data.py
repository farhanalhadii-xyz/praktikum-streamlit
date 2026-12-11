# cari_data.py - Praktikum 9: Pencarian Data
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - Pencarian", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()
st.title("Pencarian Data Penjualan")

kata = st.text_input("Kata kunci", placeholder="mis. buku, jakarta, mouse")
pilihan = ["Semua kolom teks", "produk", "kategori", "wilayah"]
kolom = st.selectbox("Cari pada kolom", pilihan)
persis = st.checkbox("Cocok persis (huruf besar/kecil tidak dibedakan)")

kolom_teks = ["produk", "kategori", "wilayah"]
if kata:
    kunci = kata.strip().lower()
    daftar = kolom_teks if kolom == "Semua kolom teks" else [kolom]
    if persis:
        cocok = df[daftar].apply(lambda s: s.str.lower() == kunci)
    else:
        cocok = df[daftar].apply(
            lambda s: s.str.contains(kunci, case=False, na=False, regex=False)
        )
    hasil = df[cocok.any(axis=1)]

    st.write(f"Ditemukan **{len(hasil)}** baris untuk kata kunci \"{kata}\".")
    if hasil.empty:
        st.warning("Tidak ada data yang cocok. Coba kata kunci lain.")
    else:
        omzet = "Rp " + f"{hasil['total'].sum():,.0f}".replace(",", ".")
        st.metric("Total omzet hasil pencarian", omzet)
        st.dataframe(hasil, hide_index=True)
else:
    st.info("Ketik kata kunci untuk mulai mencari.")
