import streamlit as st
import calendar
from datetime import datetime

st.title("📅 Kalender Interaktif")

# Pilihan tahun & bulan
tahun = st.number_input("Pilih Tahun:", min_value=1900, max_value=2100, value=datetime.now().year)
bulan = st.selectbox(
    "Pilih Bulan:",
    list(calendar.month_name)[1:],  # Mengambil nama bulan
    index=datetime.now().month - 1
)

# Konversi nama bulan ke angka
bulan_index = list(calendar.month_name).index(bulan)

# Buat kalender
cal = calendar.month(tahun, bulan_index)

# Tampilkan kalender
st.subheader(f"Kalender {bulan} {tahun}")
st.text(cal)
