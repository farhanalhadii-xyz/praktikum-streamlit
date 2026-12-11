import streamlit as st
import pandas as pd

st.set_page_config(page_title="Kasir Kantin Kampus", layout="centered")

# Daftar menu dan harga
MENU = {
    "Nasi Goreng": 15000,
    "Mie Ayam": 12000,
    "Ayam Geprek": 14000,
    "Es Teh": 4000,
    "Jus Jeruk": 8000,
}
BIAYA_BUNGKUS = 2000

# Inisialisasi penyimpanan pesanan
if "pesanan" not in st.session_state:
    st.session_state.pesanan = []

#   SIDEBAR  
with st.sidebar:
    st.header("Panel Kasir")
    nama_kasir = st.text_input("Nama Kasir", placeholder="Nama kasir bertugas")
    shift = st.selectbox("Shift Kerja", ["Pagi", "Siang"])
    st.divider()
    st.write(f"Total pesanan: **{len(st.session_state.pesanan)}**")
    if st.button("Reset Semua Transaksi"):
        st.session_state.pesanan = []
        st.rerun()

#   HEADER  
st.title("Kasir Kantin Kampus")
st.caption("Praktikum 8: Aplikasi pemesanan dengan sidebar, form, dan session_state")

if nama_kasir.strip():
    st.success(f"Kasir bertugas: {nama_kasir} (Shift {shift})")
else:
    st.warning("Isi nama kasir pada sidebar sebelum menerima pesanan.")

#   FORM PEMESANAN  
st.subheader("Form Pemesanan")

with st.form(key="form_pesanan", clear_on_submit=True):
    nama_pemesan = st.text_input("Nama Pemesan")
    menu_pilihan = st.selectbox(
        "Pilih Menu",
        list(MENU.keys()),
        format_func=lambda m: f"{m} - Rp {MENU[m]:,}",
    )
    porsi = st.number_input("Jumlah Porsi", min_value=1, max_value=20, value=1, step=1)
    bungkus = st.checkbox(f"Bungkus / take-away (+Rp {BIAYA_BUNGKUS:,}/porsi)")
    kirim = st.form_submit_button("Tambah Pesanan", type="primary")

if kirim:
    if nama_pemesan.strip() == "":
        st.error("Gagal: nama pemesan tidak boleh kosong!")
    elif not nama_kasir.strip():
        st.warning("Gagal: nama kasir pada sidebar belum diisi.")
    else:
        harga = MENU[menu_pilihan]
        tambahan = BIAYA_BUNGKUS * porsi if bungkus else 0
        total = harga * porsi + tambahan
        st.session_state.pesanan.append({
            "Pemesan": nama_pemesan.strip(),
            "Menu": menu_pilihan,
            "Harga": harga,
            "Porsi": porsi,
            "Bungkus": "Ya" if bungkus else "Tidak",
            "Total (Rp)": total,
        })
        st.success(f"Pesanan {nama_pemesan.strip()} berhasil ditambahkan.")

#   REKAP  
st.divider()
st.subheader("Rekap Pesanan")

if st.session_state.pesanan:
    df = pd.DataFrame(st.session_state.pesanan)
    st.dataframe(df, use_container_width=True)
    pendapatan = df["Total (Rp)"].sum()
    st.subheader(f"Total Pendapatan Shift {shift}: Rp {pendapatan:,}")
else:
    st.info("Belum ada pesanan. Isi form di atas untuk menambahkan.")