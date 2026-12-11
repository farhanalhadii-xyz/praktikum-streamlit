# dasbor.py - Praktikum 9: Dasbor Penjualan Terpadu
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dasbor Penjualan", layout="wide")


# 1. Fungsi bantu
@st.cache_data
def muat_data(sumber):
    df = pd.read_csv(sumber, parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


# 2. Sidebar: sumber data dan filter
st.sidebar.header("Pengaturan")
unggahan = st.sidebar.file_uploader("Unggah CSV (opsional)", type=["csv"])
df = muat_data(unggahan if unggahan is not None else "data/penjualan.csv")

semua_kategori = sorted(df["kategori"].unique())
semua_wilayah = sorted(df["wilayah"].unique())
kategori = st.sidebar.multiselect(
    "Kategori", semua_kategori, default=semua_kategori
)
wilayah = st.sidebar.multiselect("Wilayah", semua_wilayah, default=semua_wilayah)
kata = st.sidebar.text_input("Cari produk", placeholder="mis. buku")

# 3. Terapkan filter
hasil = df[df["kategori"].isin(kategori) & df["wilayah"].isin(wilayah)]
if kata:
    cocok = hasil["produk"].str.contains(kata, case=False, na=False, regex=False)
    hasil = hasil[cocok]

st.title("Dasbor Penjualan")
if hasil.empty:
    st.warning("Tidak ada data yang cocok dengan filter.")
    st.stop()

# 4. KPI
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Omzet", rupiah(hasil["total"].sum()))
k2.metric("Transaksi", len(hasil))
k3.metric("Unit Terjual", int(hasil["jumlah"].sum()))
k4.metric("Rata-rata/Transaksi", rupiah(hasil["total"].mean()))

# 5. Grafik
kiri, kanan = st.columns(2)
with kiri:
    st.subheader("Omzet per Kategori")
    st.bar_chart(hasil.groupby("kategori", as_index=False)["total"].sum(),
                 x="kategori", y="total")
with kanan:
    st.subheader("Tren Omzet Bulanan")
    tren = hasil.set_index("tanggal")["total"].resample("MS").sum().rename("omzet")
    st.line_chart(tren)

# 6. Tabel dan unduhan
st.subheader("Data Terfilter")
st.dataframe(hasil, hide_index=True)
st.download_button(
    "Unduh data terfilter (CSV)",
    data=hasil.to_csv(index=False).encode("utf-8"),
    file_name="penjualan_terfilter.csv",
    mime="text/csv",
)
