import streamlit as st

from utils.theme import apply_theme

st.set_page_config(page_title="Pengalaman & Riset", page_icon="🌍", layout="wide")
apply_theme()

st.markdown('<div class="section-label">Metodologi</div>', unsafe_allow_html=True)
st.title("🌍 Pengalaman Lapangan & Metodologi Riset")
st.markdown("Ringkasan alur kerja penelitian dari akuisisi data lapangan hingga pemodelan komputasi.")

col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.subheader("🛰️ Pemrosesan Cloud & Remote Sensing")
        st.markdown("""
        * Pemrosesan citra satelit multitemporal (**Sentinel-2 & Landsat**) secara terdistribusi melalui **Google Earth Engine (GEE)**.
        * Ekstraksi parameter biofisik seperti indeks vegetasi (**NDVI**) dan suhu permukaan daratan (**LST**) untuk analisis *Urban Heat Island* (UHI).
        * Pelatihan model *Machine Learning* (**Random Forest, LSTM, PINN**) menggunakan Google Colab untuk estimasi biomassa dan tutupan lahan.
        """)

with col2:
    with st.container(border=True):
        st.subheader("🧭 Survei Lapangan & Konservasi Tanah dan Air")
        st.markdown("""
        * Validasi titik koordinat sampel lapangan dan pemetaan batas lahan menggunakan **GPS Garmin Montana** dan **QGIS**.
        * Pemodelan hidrologi Daerah Aliran Sungai (DAS) menggunakan metode **SCS-CN** untuk evaluasi limpasan permukaan.
        * Perencanaan teknik **Konservasi Tanah dan Air (KTA)** sipil maupun vegetatif berdasarkan tingkat bahaya erosi.
        """)

st.divider()

st.markdown('<div class="section-label">Alur Kerja</div>', unsafe_allow_html=True)
st.subheader("🔄 Dari Satelit hingga Keputusan")
s1, s2, s3, s4 = st.columns(4)
with s1:
    with st.container(border=True):
        st.markdown("**1️⃣ Akuisisi Data**")
        st.caption("Sentinel-1/2, Landsat, GEDI, CHIRPS, GPM IMERG, ERA5-Land, survei GPS lapangan.")
with s2:
    with st.container(border=True):
        st.markdown("**2️⃣ Pemrosesan Cloud**")
        st.caption("Google Earth Engine & Python: komposit multitemporal, indeks spektral, ekstraksi fitur.")
with s3:
    with st.container(border=True):
        st.markdown("**3️⃣ Pemodelan**")
        st.caption("Random Forest, CatBoost, LSTM, PINN, SCS-CN, USLE — validasi spasial dan statistik.")
with s4:
    with st.container(border=True):
        st.markdown("**4️⃣ Visualisasi & Aksi**")
        st.caption("WebGIS interaktif, peta kartografi, dan rekomendasi pengelolaan berbasis bukti.")