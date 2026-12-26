import json
from pathlib import Path

import streamlit as st

from utils.i18n import t, lang
from data.research import PORTFOLIOS

SYNC_PATH = Path(__file__).resolve().parent.parent / "data" / "rs_sync.json"
sync = json.loads(SYNC_PATH.read_text(encoding="utf-8")) if SYNC_PATH.exists() else None

st.markdown(f'<div class="section-label">{t("res_label")}</div>', unsafe_allow_html=True)
st.title(t("res_title"))
st.markdown(t("res_intro"))

col_f, col_c = st.columns(2, gap="large")

for col, port in ((col_f, PORTFOLIOS[0]), (col_c, PORTFOLIOS[1])):
    with col:
        repo_data = sync["repos"].get(port["nama"]) if sync else None
        with st.container(border=True):
            st.subheader(f"{port['ikon']} {port['nama']}")
            st.caption(port["tagline"][lang()])
            st.markdown(port["deskripsi"][lang()])
            st.metric(t("stat_modules"), repo_data["jumlah_modul"] if repo_data else port["jumlah_modul"])
            st.link_button(
                t("btn_open_webgis"),
                port["web_url"],
                use_container_width=True,
                type="primary",
            )
            st.link_button(t("btn_view_repo"), port["repo_url"], use_container_width=True)

            if repo_data and repo_data["modules"]:
                with st.expander(f"{t('res_modules_expander')} ({len(repo_data['modules'])})"):
                    for mod in repo_data["modules"]:
                        judul = f"[{mod['judul']}]({mod['colab']})" if mod.get("colab") else mod["judul"]
                        st.markdown(f"**{mod['no']}. {judul}**")
                        st.caption(f"{mod['lokasi_sensor']} — {mod['ringkasan']}")

if sync:
    st.caption(f"{t('res_sync_caption')} {sync['generated_at'][:10]}")

st.divider()
st.caption(t("res_footer"))