# modul8/step4_form.py - Pengelompokan Input dengan st.form dan Sidebar
import streamlit as st
import pandas as pd
 
st.set_page_config(page_title="Modul 8 - Formulir Praktikum", layout="centered")
 
# Inisialisasi penyimpanan daftar pendaftar pada session_state
if "daftar_kelompok" not in st.session_state:
    st.session_state.daftar_kelompok = []
 
# Sidebar untuk informasi dan tombol reset data
with st.sidebar:
    st.header("Panel Admin Praktikum")
    st.write(f"Total Kelompok Terdaftar: **{len(st.session_state.daftar_kelompok)}**")
    if st.button("Hapus Semua Data"):
        st.session_state.daftar_kelompok = []
        st.rerun()
 
st.title("Formulir Pendaftaran Proyek Akhir")
st.caption("Seluruh masukan dikelompokkan dalam st.form agar dikirim serentak saat tombol ditekan.")
 
# Blok Formulir
with st.form(key="form_proyek", clear_on_submit=True):
    st.subheader("Identitas Ketua Kelompok")
    nama_ketua = st.text_input("Nama Lengkap Ketua")
    nim_ketua = st.text_input("NIM Ketua")
    prodi = st.selectbox("Program Studi", ["Informatika", "Sistem Informasi", "Sains Data"])
    jumlah_anggota = st.number_input("Jumlah Anggota (termasuk ketua)", min_value=1, max_value=5, value=3)
 
    st.subheader("Detail Rencana Proyek")
    topik = st.selectbox(
        "Tema Aplikasi Streamlit",
        ["Dashboard Keuangan", "Sistem Akademik", "Analisis Data Kesehatan", "Katalog E-Commerce"]
    )
    deskripsi = st.text_area("Deskripsi Singkat Fitur Aplikasi", height=100)
    konfirmasi = st.checkbox("Kami menyatakan data yang diisi benar dan siap dipresentasikan.")
 
    # Wajib menggunakan st.form_submit_button di dalam st.form
    submitted = st.form_submit_button("Simpan Data Kelompok", type="primary")
 
# Logika pemrosesan setelah tombol submit ditekan
if submitted:
    if nama_ketua.strip() == "" or nim_ketua.strip() == "":
        st.error("Gagal menyimpan: Nama dan NIM ketua wajib diisi!")
    elif not konfirmasi:
        st.warning("Gagal menyimpan: Silakan centang pernyataan konfirmasi terlebih dahulu.")
    else:
        st.session_state.daftar_kelompok.append({
            "NIM": nim_ketua.strip(),
            "Nama Ketua": nama_ketua.strip(),
            "Prodi": prodi,
            "Anggota": jumlah_anggota,
            "Tema Proyek": topik,
            "Deskripsi": deskripsi.strip() or "-"
        })
        st.success(f"Data kelompok **{nama_ketua}** berhasil disimpan!")
 
# Menampilkan rekap data yang telah masuk
st.divider()
st.subheader("Rekap Kelompok Terdaftar")
if len(st.session_state.daftar_kelompok) > 0:
    df_kelompok = pd.DataFrame(st.session_state.daftar_kelompok)
    st.dataframe(df_kelompok, use_container_width=True)
else:
    st.info("Belum ada data kelompok yang terdaftar. Silakan isi formulir di atas.")
