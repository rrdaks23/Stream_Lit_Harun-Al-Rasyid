import json
from pathlib import Path

import streamlit as st
from PIL import Image, UnidentifiedImageError
import folium
from streamlit_folium import st_folium

from utils.i18n import t, lang
from utils.content_loader import load_lapangan
from data.research import PORTFOLIOS, RESEARCH_SITES

BASE_DIR = Path(__file__).parent
FOTO_PATH = BASE_DIR / "assets" / "foto_profil.jpg"
CV_PATH = BASE_DIR / "assets" / "Harun_CV.pdf"
SYNC_PATH = BASE_DIR / "data" / "rs_sync.json"

ESRI_IMAGERY = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
ESRI_LABELS = "https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}"

# --- HERO ---
st.markdown(f"""
<div class="hero">
  <div class="hero-eyebrow">{t("hero_eyebrow")}</div>
  <div class="hero-title">Harun Al Rasyid</div>
  <div class="hero-sub">{t("hero_sub")}</div>
  <div class="hero-badges">
    <span class="hero-badge">🐍 Python</span>
    <span class="hero-badge">🛰️ Google Earth Engine</span>
    <span class="hero-badge">🗺️ QGIS &amp; ArcMap</span>
    <span class="hero-badge">🤖 Machine Learning</span>
    <span class="hero-badge">💧 {t("radar_hydro")}</span>
  </div>
</div>
""", unsafe_allow_html=True)

# --- PROFILE & CTA ---
col_main, col_foto = st.columns([2, 1], gap="large")

with col_main:
    st.markdown(f'<div class="section-label">{t("about_label")}</div>', unsafe_allow_html=True)
    st.markdown(t("about_body"))

    c1, c2 = st.columns(2)
    c1.link_button(t("btn_webgis_forestry"), PORTFOLIOS[0]["web_url"], use_container_width=True, type="primary")
    c2.link_button(t("btn_webgis_climate"), PORTFOLIOS[1]["web_url"], use_container_width=True, type="primary")
    c3, c4 = st.columns(2)
    c3.link_button(t("btn_github"), "https://github.com/rrdaks23", use_container_width=True)
    if CV_PATH.exists():
        with open(CV_PATH, "rb") as pdf_file:
            c4.download_button(
                t("btn_cv"),
                data=pdf_file,
                file_name="CV_Harun_Al_Rasyid.pdf",
                mime="application/pdf",
                use_container_width=True,
            )

    st.markdown(f"**{t('skills_label')}**")
    chips = [
        "Remote Sensing", "NDVI / LST / UHI", "Random Forest & LSTM",
        "SCS-CN & USLE", t("skill_kta_title").split(" ", 1)[1], "WebGIS",
        "Geospatial Automation" if lang() == "en" else "Otomatisasi Geospasial",
    ]
    st.markdown(
        "".join(f'<span class="chip">{s}</span>' for s in chips),
        unsafe_allow_html=True,
    )

with col_foto:
    if FOTO_PATH.exists():
        try:
            st.image(Image.open(FOTO_PATH), use_container_width=True)
        except UnidentifiedImageError:
            st.warning(t("photo_broken"))
    else:
        st.info(t("photo_missing"))

st.divider()

# --- RESEARCH LOCATION MAP (Esri satellite) ---
st.markdown(f'<div class="section-label">{t("map_label")}</div>', unsafe_allow_html=True)
st.subheader(t("map_title"))
st.caption(t("map_caption"))

KATEGORI = {
    t("filter_all"): None,
    t("filter_forestry"): "forestry",
    t("filter_climate"): "climate",
    t("filter_field"): "lapangan",
}
kategori = st.radio(
    "Filter:", list(KATEGORI), horizontal=True, label_visibility="collapsed"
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

m = folium.Map(location=[-2.2, 108.5], zoom_start=5, tiles=None)
folium.TileLayer(tiles=ESRI_IMAGERY, attr="Esri World Imagery", name="Esri Satellite").add_to(m)
folium.TileLayer(tiles=ESRI_LABELS, attr="Esri", name="Labels", overlay=True, control=False).add_to(m)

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
        f"<a href='{site['colab']}' target='_blank'>{t('popup_colab')}</a>"
        if site.get("colab") else ""
    )
    ringkasan = site["ringkasan"]
    if isinstance(ringkasan, dict):
        ringkasan = ringkasan.get(lang(), ringkasan["en"])
    popup_html = (
        f"<div style='font-family:Inter,sans-serif;font-size:13px;max-width:260px'>"
        f"<b>{site['nama']}</b><br>"
        f"<i>{site['lokasi']}</i><br>"
        f"<span style='color:#555'>{ringkasan}</span><br>{link}</div>"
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
sync = json.loads(SYNC_PATH.read_text(encoding="utf-8")) if SYNC_PATH.exists() else None
jumlah_modul = sum(r["jumlah_modul"] for r in sync["repos"].values()) if sync else 9

st.markdown(f'<div class="section-label">{t("stats_label")}</div>', unsafe_allow_html=True)
m1, m2, m3, m4 = st.columns(4)
m1.metric(t("stat_modules"), str(jumlah_modul))
m2.metric(t("stat_webgis"), "2")
m3.metric(t("stat_regions"), t("stat_regions_val"))
m4.metric(t("stat_status"), t("stat_status_val"))

st.divider()

# --- EDUCATION & INTERESTS ---
st.markdown(f'<div class="section-label">{t("edu_label")}</div>', unsafe_allow_html=True)
st.subheader(t("edu_title"))
col_edu, col_int = st.columns(2, gap="large")

with col_edu:
    with st.container(border=True):
        st.markdown(f"### {t('edu_card_title')}")
        st.markdown(t("edu_card_body"))

with col_int:
    with st.container(border=True):
        st.markdown(f"### {t('int_card_title')}")
        st.markdown(t("int_card_body"))

st.divider()
st.caption(t("footer"))