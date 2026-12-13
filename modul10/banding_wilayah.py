from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Perbandingan Wilayah", layout="wide")
BERKAS_DATA = Path(__file__).resolve().parent.parent / "data" / "penjualan.csv"

@st.cache_data
def muat_data():
    df = pd.read_csv(BERKAS_DATA, parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


def rupiah(angka):
    tanda = "-" if angka < 0 else ""
    return tanda + "Rp " + f"{abs(angka):,.0f}".replace(",", ".")


df = muat_data()
daftar_wilayah = sorted(df["wilayah"].unique())

st.title("Perbandingan Omzet Dua Wilayah")

kiri, kanan = st.columns(2)
wil_a = kiri.selectbox("Wilayah pertama", daftar_wilayah, index=0)
wil_b = kanan.selectbox("Wilayah kedua", daftar_wilayah, index=1)

if wil_a == wil_b:
    st.warning("Pilih dua wilayah yang berbeda.")
    st.stop()

omzet_a = df.loc[df["wilayah"] == wil_a, "total"].sum()
omzet_b = df.loc[df["wilayah"] == wil_b, "total"].sum()
selisih = omzet_a - omzet_b

k1, k2, k3 = st.columns(3)
k1.metric(f"Omzet {wil_a}", rupiah(omzet_a))
k2.metric(f"Omzet {wil_b}", rupiah(omzet_b))
k3.metric(
    f"Selisih ({wil_a} - {wil_b})",
    rupiah(selisih),
    delta=f"{selisih / omzet_b * 100:+.1f}% terhadap {wil_b}" if omzet_b > 0 else None,
)

if selisih > 0:
    st.caption(f"Omzet {wil_a} lebih tinggi daripada {wil_b}.")
elif selisih < 0:
    st.caption(f"Omzet {wil_b} lebih tinggi daripada {wil_a}.")
else:
    st.caption("Omzet kedua wilayah sama besar.")

st.header("Omzet Bulanan", divider="blue")
dua = df[df["wilayah"].isin([wil_a, wil_b])]
tren = (
    dua.set_index("tanggal")
    .groupby("wilayah")["total"]
    .resample("MS")
    .sum()
    .unstack(0)
    .fillna(0)
    .reindex(columns=[wil_a, wil_b])
)
st.line_chart(tren)

with st.expander("Lihat tabel data tren"):
    st.dataframe(tren)
