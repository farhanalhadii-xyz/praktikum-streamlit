# modul8/step3_sidebar.py - Tata Letak Sidebar
import streamlit as st
 
st.set_page_config(page_title="Modul 8 - Sidebar", layout="wide")
 
# Menyusun seluruh kontrol navigasi dan filter di dalam blok konteks sidebar
with st.sidebar:
    st.header("Navigasi Aplikasi")
    menu = st.selectbox(
        "Pilih Halaman",
        ["Beranda", "Simulasi Nilai Akhir", "Tentang Aplikasi"]
    )
    st.divider()
    st.subheader("Pengaturan Tampilan")
    tampilkan_rumus = st.checkbox("Tampilkan bobot penilaian", value=True)
    semester_aktif = st.selectbox("Tahun Akademik", ["2026/2027 Ganjil", "2025/2026 Genap"])
    st.caption(f"Periode aktif: {semester_aktif}")
 
# Area Konten Utama menyesuaikan pilihan pada Sidebar
if menu == "Beranda":
    st.title("Sistem Informasi Akademik Praktikum")
    st.write(f"Selamat datang pada portal akademik periode **{semester_aktif}**.")
    st.info("Gunakan panel di sebelah kiri (Sidebar) untuk berpindah ke halaman Simulasi Nilai.")
 
elif menu == "Simulasi Nilai Akhir":
    st.title("Simulasi Perhitungan Nilai Akhir")
    if tampilkan_rumus:
        st.info("Bobot Penilaian: Tugas (30%) + UTS (30%) + UAS (40%)")
 
    nama_mhs = st.text_input("Nama Mahasiswa", value="Budi Santoso")
    nilai_tugas = st.number_input("Nilai Tugas (0-100)", min_value=0.0, max_value=100.0, value=80.0)
    nilai_uts = st.number_input("Nilai UTS (0-100)", min_value=0.0, max_value=100.0, value=75.0)
    nilai_uas = st.number_input("Nilai UAS (0-100)", min_value=0.0, max_value=100.0, value=85.0)
 
    if st.button("Hitung Indeks Prestasi", type="primary"):
        nilai_akhir = (0.3 * nilai_tugas) + (0.3 * nilai_uts) + (0.4 * nilai_uas)
        if nilai_akhir >= 85:
            grade = "A"
        elif nilai_akhir >= 70:
            grade = "B"
        elif nilai_akhir >= 55:
            grade = "C"
        else:
            grade = "D"
 
        st.success(f"Mahasiswa **{nama_mhs}** memperoleh Nilai Akhir: **{nilai_akhir:.2f}** (Grade **{grade}**)")
 
else:
    st.title("Tentang Aplikasi")
    st.write("Aplikasi ini dibuat pada Praktikum 8 Pemrograman Web menggunakan komponen `st.sidebar`.")
