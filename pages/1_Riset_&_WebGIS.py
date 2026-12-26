import json
from pathlib import Path

import streamlit as st

from utils.theme import apply_theme
from data.research import PORTFOLIOS

st.set_page_config(
    page_title="Riset & WebGIS — Harun Al Rasyid",
    page_icon="🛰️",
    layout="wide",
)
apply_theme()

SYNC_PATH = Path(__file__).resolve().parent.parent / "data" / "rs_sync.json"
sync = json.loads(SYNC_PATH.read_text(encoding="utf-8")) if SYNC_PATH.exists() else None

st.markdown('<div class="section-label">Portofolio Riset</div>', unsafe_allow_html=True)
st.title("🛰️ Riset & WebGIS")
st.markdown("""
Dua portofolio penginderaan jauh yang saya kembangkan. Jelajahi analisis
lengkapnya melalui **WebGIS interaktif** masing-masing, atau lihat kode dan
notebook di repository GitHub.
""")

col_f, col_c = st.columns(2, gap="large")

for col, port in ((col_f, PORTFOLIOS[0]), (col_c, PORTFOLIOS[1])):
    with col:
        repo_data = sync["repos"].get(port["nama"]) if sync else None
        with st.container(border=True):
            st.subheader(f"{port['ikon']} {port['nama']}")
            st.caption(port["tagline"])
            st.markdown(port["deskripsi"])
            st.metric("Modul Riset", repo_data["jumlah_modul"] if repo_data else port["jumlah_modul"])
            st.link_button(
                "🌍 Buka WebGIS Interaktif",
                port["web_url"],
                use_container_width=True,
                type="primary",
            )
            st.link_button("🐙 Lihat Repository GitHub", port["repo_url"], use_container_width=True)

            if repo_data and repo_data["modules"]:
                with st.expander(f"📑 Daftar Modul ({len(repo_data['modules'])})"):
                    for mod in repo_data["modules"]:
                        judul = f"[{mod['judul']}]({mod['colab']})" if mod.get("colab") else mod["judul"]
                        st.markdown(f"**{mod['no']}. {judul}**")
                        st.caption(f"{mod['lokasi_sensor']} — {mod['ringkasan']}")

if sync:
    st.caption(f"🔄 Data modul disinkronkan otomatis dari GitHub • terakhir: {sync['generated_at'][:10]}")

st.divider()
st.caption("© 2026 Harun Al Rasyid • Sebaran lokasi seluruh riset tersedia di halaman utama.")