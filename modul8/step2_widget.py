# modul8/step2_widget.py - Tombol, Input, Selectbox, dan Checkbox
import streamlit as st
 
st.set_page_config(page_title="Modul 8 - Widget Dasar", layout="centered")
 
st.title("Kalkulator Registrasi Seminar Nasional")
st.caption("Latihan penggunaan st.text_input, st.number_input, st.selectbox, st.checkbox, dan st.button")
 
# 1. Input Teks dan Angka
nama_peserta = st.text_input("Nama Lengkap Peserta", placeholder="Masukkan nama sesuai KTM/KTP")
jumlah_tiket = st.number_input("Jumlah Tiket", min_value=1, max_value=10, value=1, step=1)
 
# 2. Selectbox untuk Kategori Tiket
paket_harga = {
    "Reguler (Sertifikat Digital)": 50000,
    "VIP (Sertifikat + Kit Seminar)": 100000,
    "Workshop Intensif (Full Day)": 175000,
}
pilihan_paket = st.selectbox("Pilih Paket Seminar", list(paket_harga.keys()))
 
# 3. Checkbox untuk Kondisi Tambahan (Conditional Rendering)
is_mahasiswa = st.checkbox("Saya adalah Mahasiswa Aktif (Diskon 20%)")
nim_peserta = ""
if is_mahasiswa:
    nim_peserta = st.text_input("Nomor Induk Mahasiswa (NIM)", placeholder="Contoh: 240102001")
 
setuju_syarat = st.checkbox("Saya menyetujui ketentuan pendaftaran yang berlaku.")
 
# 4. Tombol Aksi
if st.button("Hitung Total Biaya", type="primary"):
    if nama_peserta.strip() == "":
        st.error("Nama peserta tidak boleh kosong!")
    elif is_mahasiswa and nim_peserta.strip() == "":
        st.warning("Silakan isi NIM Anda untuk mengklaim diskon mahasiswa.")
    elif not setuju_syarat:
        st.warning("Anda harus mencentang persetujuan ketentuan pendaftaran terlebih dahulu.")
    else:
        harga_satuan = paket_harga[pilihan_paket]
        subtotal = harga_satuan * jumlah_tiket
        diskon = int(0.20 * subtotal) if is_mahasiswa else 0
        total_bayar = subtotal - diskon
 
        st.success(f"Rincian Biaya untuk **{nama_peserta}**")
        st.write(f"- Paket Dipilih: **{pilihan_paket}** (Rp {harga_satuan:,}/tiket)")
        st.write(f"- Jumlah Tiket: **{jumlah_tiket}**")
        st.write(f"- Potongan Diskon: **Rp {diskon:,}**")
        st.subheader(f"Total Pembayaran: Rp {total_bayar:,}")
