import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pencarian Lanjutan", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


df = muat_data()

st.title("Pencarian Data Penjualan (Lanjutan)")

kata = st.text_input(
    "Kata kunci (pisahkan dengan koma)", placeholder="mis. buku, mouse, jakarta"
)
pilihan = ["Semua kolom teks", "produk", "kategori", "wilayah"]
kolom = st.selectbox("Cari pada kolom", pilihan)
persis = st.checkbox("Cocok persis (huruf besar/kecil tidak dibedakan)")

harga_min = int(df["harga_satuan"].min())
harga_max = int(df["harga_satuan"].max())
rentang = st.slider(
    "Rentang harga satuan (Rp)",
    min_value=harga_min,
    max_value=harga_max,
    value=(harga_min, harga_max),
    step=1000,
)

kunci = [k.strip().lower() for k in kata.split(",") if k.strip()]
kolom_teks = ["produk", "kategori", "wilayah"]
daftar = kolom_teks if kolom == "Semua kolom teks" else [kolom]

hasil = df[df["harga_satuan"].between(rentang[0], rentang[1])]

if kunci:
    cocok = pd.Series(False, index=hasil.index)
    for k in kunci:
        if persis:
            m = hasil[daftar].apply(lambda s: s.str.lower() == k)
        else:
            m = hasil[daftar].apply(
                lambda s: s.str.contains(k, case=False, na=False, regex=False)
            )
        cocok = cocok | m.any(axis=1)
    hasil = hasil[cocok]
    st.write(f"Ditemukan **{len(hasil)}** baris untuk kata kunci: {', '.join(kunci)}.")
else:
    st.info("Kata kunci kosong: hanya filter rentang harga yang diterapkan.")
    st.write(f"Ditemukan **{len(hasil)}** baris pada rentang harga terpilih.")

if hasil.empty:
    st.warning("Tidak ada data yang cocok. Coba kata kunci atau rentang harga lain.")
else:
    st.metric("Total omzet hasil pencarian", rupiah(hasil["total"].sum()))
    st.dataframe(hasil, hide_index=True)
    st.download_button(
        "Unduh hasil (CSV)",
        data=hasil.to_csv(index=False).encode("utf-8"),
        file_name="hasil_pencarian.csv",
        mime="text/csv",
    )
