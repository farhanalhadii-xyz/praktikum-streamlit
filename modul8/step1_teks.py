# modul8/step1_teks.py - Hierarki Judul dan Teks
import streamlit as st
 
st.set_page_config(page_title="Modul 8 - Judul & Teks", layout="centered")
 
# 1. Hierarki Judul
st.title("Portal Akademik Mahasiswa")
st.caption("Modul Praktikum 8: Eksplorasi Komponen UI Streamlit")
st.divider()
 
st.header("1. Informasi Umum Perkuliahan")
st.subheader("1.1 Deskripsi Mata Kuliah Pemrograman Web")
 
# 2. Variasi Penampilan Teks
st.write(
    "Mata kuliah ini membahas pengembangan aplikasi web modern menggunakan "
    "**Python** dan framework **Streamlit** tanpa perlu menulis tag HTML secara manual."
)
 
st.markdown("""
Fitur utama yang dipelajari pada pertemuan ini meliputi:
* **Tipografi Teks**: Pengaturan judul, subjudul, dan *caption*.
* **Widget Interaktif**: Penggunaan `st.button`, `st.text_input`, dan `st.selectbox`.
* **Tata Letak**: Pengelolaan `st.sidebar` dan `st.form`.
""")
 
st.text("Ini adalah st.text(): format monospace mentah tanpa **pemrosesan** Markdown.")
 
# 3. Menampilkan Potongan Kode
st.subheader("1.2 Contoh Sintaks Dasar")
contoh_kode = '''import streamlit as st
st.title("Halo Streamlit")'''
st.code(contoh_kode, language="python")
 
# 4. Kotak Status / Notifikasi
st.subheader("1.3 Komponen Status & Peringatan")
st.info("Informasi: Server berjalan secara lokal pada port 8501.")
st.success("Berhasil: Seluruh komponen teks berhasil dimuat.")
st.warning("Peringatan: Pastikan lingkungan virtual (.venv) selalu aktif.")
st.error("Galat: Contoh pesan kesalahan validasi sistem.")

