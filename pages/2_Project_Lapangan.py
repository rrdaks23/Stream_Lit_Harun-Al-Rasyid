from pathlib import Path

import streamlit as st

from utils.theme import apply_theme
from utils.content_loader import load_lapangan, render_markdown_with_images

st.set_page_config(page_title="Project Lapangan", page_icon="🥾", layout="wide")
apply_theme()

st.markdown('<div class="section-label">Kegiatan Lapangan</div>', unsafe_allow_html=True)
st.title("🥾 Project Lapangan")
st.markdown("""
Dokumentasi survei, konservasi, dan pengabdian masyarakat di lapangan.
Project dengan koordinat otomatis tampil di **peta sebaran riset** halaman utama.
""")

projects = load_lapangan()

if not projects:
    st.info("""
    📂 Belum ada project lapangan. Tambahkan folder project di `content/lapangan/`
    (salin dari `_template/`), lalu push ke GitHub — halaman ini akan memuatnya otomatis.
    Panduan lengkap: `content/lapangan/README.md`.
    """)
else:
    kategori_list = ["Semua"] + sorted({p.get("kategori", "Lainnya") for p in projects})
    pilihan = st.selectbox("Filter kategori:", kategori_list)
    tampil = projects if pilihan == "Semua" else [p for p in projects if p.get("kategori", "Lainnya") == pilihan]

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
                st.markdown("**Peralatan/Metode:** " + " ".join(f"`{t}`" for t in proj["tools"]))

            with st.expander("📖 Dokumentasi Lengkap"):
                render_markdown_with_images(proj["body"], Path(proj["dir"]))

            img_dir = Path(proj["dir"]) / "images"
            if img_dir.exists():
                fotos = sorted(
                    p for p in img_dir.iterdir()
                    if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
                )
                if fotos:
                    with st.expander(f"📷 Galeri Foto ({len(fotos)})"):
                        cols = st.columns(min(3, len(fotos)))
                        for i, foto in enumerate(fotos):
                            cols[i % 3].image(str(foto), use_container_width=True)

st.divider()
st.caption("© 2026 Harun Al Rasyid • Konten dimuat otomatis dari folder content/lapangan/")