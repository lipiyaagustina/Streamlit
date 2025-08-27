import streamlit as st

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Aplikasi Multi Fitur", page_icon="🧮", layout="wide")

st.title("🧮 Aplikasi Multi Fitur")
st.markdown("Selamat datang! Pilih fitur yang ingin digunakan 👇")

# ---------------- TAB NAVIGATION ----------------
tab1, tab2, tab3 = st.tabs(["🔢 Kalkulator", "🌡️ Konversi Suhu", "📈 Deret Fibonacci"])

# ---------------- TAB 1: Kalkulator ----------------
with tab1:
    st.header("🔢 Kalkulator Sederhana")
    num1 = st.number_input("Masukkan angka pertama:", value=0)
    num2 = st.number_input("Masukkan angka kedua:", value=0)
    operator = st.selectbox("Pilih operator:", ["+", "-", "×", "÷"])

    if st.button("Hitung"):
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "×":
            result = num1 * num2
        elif operator == "÷":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Error: Pembagian dengan nol"
        st.success(f"Hasil: {result}")

# ---------------- TAB 2: Konversi Suhu ----------------
with tab2:
    st.header("🌡️ Konversi Suhu")
    suhu = st.number_input("Masukkan nilai suhu:", value=0.0)
    satuan_asal = st.selectbox("Dari:", ["Celcius", "Reamur", "Fahrenheit"])
    satuan_tujuan = st.selectbox("Ke:", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi"):
        hasil = suhu
        # Konversi ke Celcius dulu
        if satuan_asal == "Reamur":
            hasil = suhu * 5/4
        elif satuan_asal == "Fahrenheit":
            hasil = (suhu - 32) * 5/9

        # Dari Celcius ke target
        if satuan_tujuan == "Reamur":
            hasil = hasil * 4/5
        elif satuan_tujuan == "Fahrenheit":
            hasil = hasil * 9/5 + 32

        st.success(f"Hasil konversi: {hasil:.2f} {satuan_tujuan}")

# ---------------- TAB 3: Deret Fibonacci ----------------
with tab3:
    st.header("📈 Deret Fibonacci")
    n = st.number_input("Masukkan jumlah bilangan:", min_value=1, step=1, value=5)

    if st.button("Generate"):
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i-1] + fib[i-2])
        st.success(f"Deret Fibonacci ({n} bilangan): {fib[:n]}")
