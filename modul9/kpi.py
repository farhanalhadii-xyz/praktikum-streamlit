# kpi.py - Praktikum 9: KPI (Key Performance Indicator)
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - KPI", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    df["bulan"] = df["tanggal"].dt.to_period("M").astype(str)
    return df


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")
def hitung_kpi(d):
    omzet = d["total"].sum()
    transaksi = len(d)
    return {
        "omzet": omzet,
        "transaksi": transaksi,
        "unit": d["jumlah"].sum(),
        "rata": omzet / transaksi if transaksi > 0 else 0,
    }


def persen_delta(sekarang, sebelum):
    if sebelum == 0:
        return None
    return f"{(sekarang - sebelum) / sebelum * 100:+.1f}%"


df = muat_data()
st.title("KPI Penjualan Bulanan")

daftar_bulan = sorted(df["bulan"].unique())
bulan = st.selectbox("Pilih bulan", daftar_bulan, index=len(daftar_bulan) - 1)
posisi = daftar_bulan.index(bulan)

kini = hitung_kpi(df[df["bulan"] == bulan])
lalu = None
if posisi > 0:
    lalu = hitung_kpi(df[df["bulan"] == daftar_bulan[posisi - 1]])

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Omzet", rupiah(kini["omzet"]),
          delta=persen_delta(kini["omzet"], lalu["omzet"]) if lalu else None)
k2.metric("Jumlah Transaksi", kini["transaksi"],
          delta=int(kini["transaksi"] - lalu["transaksi"]) if lalu else None)
k3.metric("Unit Terjual", int(kini["unit"]),
          delta=int(kini["unit"] - lalu["unit"]) if lalu else None)
k4.metric("Rata-rata per Transaksi", rupiah(kini["rata"]),
          delta=persen_delta(kini["rata"], lalu["rata"]) if lalu else None)

if lalu:
    st.caption(f"Delta dibandingkan bulan sebelumnya ({daftar_bulan[posisi - 1]}).")
else:
    st.caption("Bulan pertama: belum ada pembanding.")

# Produk terlaris pada bulan terpilih
bulan_ini = df[df["bulan"] == bulan]
terlaris = bulan_ini.groupby("produk")["jumlah"].sum().sort_values(ascending=False)
st.subheader("Tiga Produk Terlaris (unit)")
st.dataframe(terlaris.head(3).rename("unit"))
