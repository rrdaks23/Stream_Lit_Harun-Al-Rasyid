from pathlib import Path

import streamlit as st

from utils.i18n import t, lang
from utils.content_loader import load_lapangan, render_markdown_with_images

st.markdown(f'<div class="section-label">{t("field_label")}</div>', unsafe_allow_html=True)
st.title(t("field_title"))
st.markdown(t("field_intro"))

projects = load_lapangan(lang())

if not projects:
    st.info(t("field_empty"))
else:
    kategori_list = [t("filter_all")] + sorted({p.get("kategori", "Lainnya") for p in projects})
    pilihan = st.selectbox(t("field_filter"), kategori_list)
    tampil = projects if pilihan == t("filter_all") else [p for p in projects if p.get("kategori", "Lainnya") == pilihan]

    for proj in tampil:
        with st.container(border=True):
            st.subheader(proj["judul"])
            info = []
            if proj.get("tanggal"):
                info.append(f"📅 {proj['tanggal']}")
            if proj.get("lokasi"):
                info.append(f"📍 {proj['lokasi']}")
            if proj.get("status"):
                info.append(f"🏷️ {proj['status']}")
            st.caption(" &nbsp;•&nbsp; ".join(info))
            if proj.get("kategori"):
                st.markdown(f'<span class="chip">{proj["kategori"]}</span>', unsafe_allow_html=True)
            if proj.get("ringkasan"):
                st.write(proj["ringkasan"])
            if proj.get("tools"):
                st.markdown(t("field_tools") + " " + " ".join(f"`{x}`" for x in proj["tools"]))

            with st.expander(t("field_doc_expander")):
                render_markdown_with_images(proj["body"], Path(proj["dir"]))

            img_dir = Path(proj["dir"]) / "images"
            if img_dir.exists():
                fotos = sorted(
                    p for p in img_dir.iterdir()
                    if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
                )
                if fotos:
                    with st.expander(f"{t('field_gallery')} ({len(fotos)})"):
                        cols = st.columns(min(3, len(fotos)))
                        for i, foto in enumerate(fotos):
                            cols[i % 3].image(str(foto), use_container_width=True)

st.divider()
st.caption(t("field_footer"))