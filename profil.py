import streamlit as st

st.set_page_config(page_title="Halaman Profil", layout="centered")

st.title("Halaman Profil Mahasiswa")

nama = st.text_input("Nama", value="")
nim = st.text_input("NIM", value="")
prodi = st.selectbox(
    "Program Studi",
    ["Informatika", "Sistem Informasi", "Sains Data"],
    index=2,
)

st.subheader("Data Anda")

if nama and nim:
    kol1, kol2, kol3 = st.columns(3)
    kol1.metric("Nama", nama)
    kol2.metric("NIM", nim)
    kol3.metric("Program Studi", prodi)
else:
    st.info("Isi nama dan NIM untuk menampilkan profil.")