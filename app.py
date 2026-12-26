import streamlit as st
from pathlib import Path
from PIL import Image, UnidentifiedImageError
import folium
from streamlit_folium import st_folium

from utils.theme import apply_theme, is_dark
from utils.content_loader import load_lapangan
from data.research import PORTFOLIOS, RESEARCH_SITES

st.set_page_config(
    page_title="Harun Al Rasyid — Portofolio Riset & Geospasial",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()

BASE_DIR = Path(__file__).parent
FOTO_PATH = BASE_DIR / "assets" / "foto_profil.jpg"
CV_PATH = BASE_DIR / "assets" / "Harun_CV.pdf"

# --- HERO ---
st.markdown("""
<div class="hero">
  <div class="hero-eyebrow">Portofolio Riset &amp; Geospasial</div>
  <div class="hero-title">Harun Al Rasyid</div>
  <div class="hero-sub">
    Mahasiswa Manajemen Hutan IPB University — memetakan dinamika hutan, iklim,
    dan air Indonesia melalui penginderaan jauh, Google Earth Engine, dan
    machine learning spasial.
  </div>
  <div class="hero-badges">
    <span class="hero-badge">🐍 Python</span>
    <span class="hero-badge">🛰️ Google Earth Engine</span>
    <span class="hero-badge">🗺️ QGIS &amp; ArcMap</span>
    <span class="hero-badge">🤖 Machine Learning</span>
    <span class="hero-badge">💧 Hidrologi DAS</span>
  </div>
</div>
""", unsafe_allow_html=True)

# --- PROFIL & CTA ---
col_main, col_foto = st.columns([2, 1], gap="large")

with col_main:
    st.markdown('<div class="section-label">Tentang Saya</div>', unsafe_allow_html=True)
    st.markdown("""
    Saya membangun analisis berbasis bukti spasial untuk konservasi hutan,
    klimatologi perkotaan, dan pengelolaan daerah aliran sungai — dari akuisisi
    citra satelit multitemporal hingga pemodelan prediktif dan WebGIS interaktif.
    Dua portofolio riset saya dapat dijelajahi langsung melalui tombol di bawah.
    """)

    c1, c2 = st.columns(2)
    c1.link_button("🌳 WebGIS Kehutanan", PORTFOLIOS[0]["web_url"], use_container_width=True, type="primary")
    c2.link_button("🌦️ WebGIS Klimatologi", PORTFOLIOS[1]["web_url"], use_container_width=True, type="primary")
    c3, c4 = st.columns(2)
    c3.link_button("🐙 GitHub", "https://github.com/rrdaks23", use_container_width=True)
    if CV_PATH.exists():
        with open(CV_PATH, "rb") as pdf_file:
            c4.download_button(
                "📄 Unduh CV",
                data=pdf_file,
                file_name="CV_Harun_Al_Rasyid.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

    st.markdown("**Fokus keahlian**")
    st.markdown(
        "".join(f'<span class="chip">{s}</span>' for s in [
            "Remote Sensing", "NDVI / LST / UHI", "Random Forest & LSTM",
            "SCS-CN & USLE", "Konservasi Tanah–Air", "WebGIS", "Automasi Geospasial",
        ]),
        unsafe_allow_html=True,
    )

with col_foto:
    if FOTO_PATH.exists():
        try:
            st.image(Image.open(FOTO_PATH), use_container_width=True)
        except UnidentifiedImageError:
            st.warning("⚠️ File `assets/foto_profil.jpg` rusak atau bukan format JPG/PNG yang valid.")
    else:
        st.info("📌 Letakkan foto profil di `assets/foto_profil.jpg`.")

st.divider()

# --- PETA LOKASI RISET ---
st.markdown('<div class="section-label">Sebaran Riset</div>', unsafe_allow_html=True)
st.subheader("📍 Lokasi Proyek di Indonesia")
st.caption("Klik marker untuk melihat ringkasan dan tautan. Hijau = kehutanan, biru = klimatologi & hidrometeorologi, oranye = project lapangan.")

KATEGORI = {
    "Semua": None,
    "🌳 Kehutanan": "forestry",
    "🌦️ Klimatologi & Hidrometeorologi": "climate",
    "🥾 Project Lapangan": "lapangan",
}
kategori = st.radio(
    "Filter kategori:", list(KATEGORI), horizontal=True, label_visibility="collapsed"
)

lapangan_sites = [
    {
        "nama": p["judul"],
        "lokasi": p.get("lokasi", ""),
        "lat": p["lat"],
        "lon": p["lon"],
        "portofolio": "lapangan",
        "ringkasan": p.get("ringkasan", ""),
        "colab": None,
    }
    for p in load_lapangan()
    if p.get("lat") is not None and p.get("lon") is not None
]

m = folium.Map(
    location=[-2.2, 108.5],
    zoom_start=5,
    tiles="CartoDB dark_matter" if is_dark() else "CartoDB positron",
)

MARKER_STYLE = {
    "forestry": ("green", "leaf"),
    "climate": ("blue", "cloud"),
    "lapangan": ("orange", "camera"),
}

for site in RESEARCH_SITES + lapangan_sites:
    if KATEGORI[kategori] and site["portofolio"] != KATEGORI[kategori]:
        continue
    warna, ikon = MARKER_STYLE[site["portofolio"]]
    link = (
        f"<a href='{site['colab']}' target='_blank'>📒 Buka di Colab</a>"
        if site.get("colab") else ""
    )
    popup_html = (
        f"<div style='font-family:Inter,sans-serif;font-size:13px;max-width:260px'>"
        f"<b>{site['nama']}</b><br>"
        f"<i>{site['lokasi']}</i><br>"
        f"<span style='color:#555'>{site['ringkasan']}</span><br>{link}</div>"
    )
    folium.Marker(
        location=[site["lat"], site["lon"]],
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=site["nama"],
        icon=folium.Icon(color=warna, icon=ikon, prefix="fa"),
    ).add_to(m)

st_folium(m, height=430, use_container_width=True, returned_objects=[])

st.divider()

# --- QUICK STATS ---
st.markdown('<div class="section-label">Rekam Jejak</div>', unsafe_allow_html=True)
m1, m2, m3, m4 = st.columns(4)
m1.metric("Modul Riset", "9")
m2.metric("WebGIS Interaktif", "2")
m3.metric("Wilayah Kajian", "5+ provinsi")
m4.metric("Status", "Terbuka Kolaborasi")

st.divider()

# --- PENDIDIKAN & KEPEMINATAN ---
st.markdown('<div class="section-label">Latar Belakang</div>', unsafe_allow_html=True)
st.subheader("🎓 Pendidikan & Perjalanan Kepeminatan")
col_edu, col_int = st.columns(2, gap="large")

with col_edu:
    with st.container(border=True):
        st.markdown("### 🏛️ Pendidikan")
        st.markdown("""
        **IPB University (Institut Pertanian Bogor)**
        *S1 Manajemen Hutan — Fakultas Kehutanan dan Lingkungan*
        * Fokus studi: hidrologi hutan, pengelolaan daerah aliran sungai (DAS), dan perencanaan sumber daya hutan.
        * Aktif dalam Kelompok Studi Hidrologi Hutan serta riset lapangan dan pengabdian masyarakat.

        **Pendidikan Menengah — Kota Payakumbuh, Sumatera Barat**
        """)

with col_int:
    with st.container(border=True):
        st.markdown("### 🌱 Kepeminatan")
        st.markdown("""
        * **Hidrologi Hutan & DAS:** dinamika tata air, limpasan permukaan (SCS-CN), pemodelan hidrologi spasial.
        * **Konservasi Tanah & Air:** evaluasi bahaya erosi (USLE), teknik konservasi vegetatif dan sipil teknis.
        * **Remote Sensing & WebGIS:** citra multitemporal Sentinel & Landsat via GEE untuk karbon, NDVI, dan LST/UHI.
        * **Machine Learning:** otomatisasi geospasial dengan Python, Random Forest, LSTM, dan PINN.
        """)

st.divider()
st.caption("© 2026 Harun Al Rasyid • Dibangun dengan Python & Streamlit • [GitHub](https://github.com/rrdaks23)")