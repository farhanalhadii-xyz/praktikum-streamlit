import streamlit as st

st.set_page_config(page_title="Kalkulator", layout="centered")

st.title("Kalkulator Sederhana")

kol1, kol2 = st.columns(2)
a = kol1.number_input("Bilangan pertama", value=0.0, format="%.4f")
b = kol2.number_input("Bilangan kedua", value=0.0, format="%.4f")

operasi = st.selectbox("Operasi", ["+", "-", "x", ":", "pangkat"])

if st.button("Hitung"):
    hasil = None
    if operasi == "+":
        hasil = a + b
    elif operasi == "-":
        hasil = a - b
    elif operasi == "x":
        hasil = a * b
    elif operasi == ":":
        if b == 0:
            st.error("Pembagian dengan nol tidak diperbolehkan.")
        else:
            hasil = a / b
    elif operasi == "pangkat":
        try:
            hasil = a ** b
            if isinstance(hasil, complex):
                st.error("Hasil berupa bilangan kompleks, tidak didukung.")
                hasil = None
        except (OverflowError, ZeroDivisionError):
            st.error("Hasil terlalu besar atau tidak terdefinisi.")

    if hasil is not None:
        st.success(f"Hasil: {a} {operasi} {b} = {hasil}")