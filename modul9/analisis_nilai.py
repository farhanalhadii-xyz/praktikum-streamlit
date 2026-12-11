import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Analisis Nilai Mahasiswa", layout="wide")

@st.cache_data
def muat_data():
    df = pd.read_csv("data/nilai.csv", dtype={"nim": str})
    df["nilai_akhir"] = 0.4 * df["nilai_uts"] + 0.6 * df["nilai_uas"]
    return df


def angka(x):
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


df = muat_data()

st.sidebar.header("Filter Data")
semua_prodi = sorted(df["prodi"].unique())
prodi = st.sidebar.multiselect("Program studi", semua_prodi, default=semua_prodi)

st.title("Analisis Nilai Mahasiswa")

hasil = df[df["prodi"].isin(prodi)]
st.write(f"Data terpilih: **{len(hasil)}** dari {len(df)} mahasiswa.")

if hasil.empty:
    st.warning("Pilih minimal satu program studi pada sidebar.")
    st.stop()

tertinggi = hasil.loc[hasil["nilai_akhir"].idxmax()]
persen_lulus = (hasil["nilai_akhir"] >= 60).mean() * 100

k1, k2, k3 = st.columns(3)
k1.metric("Rata-rata nilai akhir", angka(hasil["nilai_akhir"].mean()))
k2.metric("Nilai tertinggi", angka(tertinggi["nilai_akhir"]))
k2.caption(f"{tertinggi['nama']} ({tertinggi['prodi']})")
k3.metric("Nilai akhir 60 ke atas", f"{persen_lulus:.1f}%".replace(".", ","))

st.header("Rata-rata Nilai Akhir per Program Studi", divider="blue")
rata = hasil.groupby("prodi", as_index=False)["nilai_akhir"].mean()
st.bar_chart(rata, x="prodi", y="nilai_akhir")

st.header("Histogram Nilai Akhir", divider="blue")
tepi = np.arange(0, 101, 10)
cacah, _ = np.histogram(hasil["nilai_akhir"], bins=tepi)
label = [f"{i + 1:02d}: {tepi[i]}-{tepi[i + 1]}" for i in range(len(cacah))]
hist = pd.DataFrame({"rentang": label, "mahasiswa": cacah})
st.bar_chart(hist, x="rentang", y="mahasiswa")

with st.expander("Lihat tabel data"):
    tabel = hasil.copy()
    tabel["nilai_akhir"] = tabel["nilai_akhir"].round(2)
    st.dataframe(tabel.sort_values("nilai_akhir", ascending=False), hide_index=True)
