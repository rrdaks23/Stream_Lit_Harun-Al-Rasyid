import streamlit as st
from urllib.parse import quote

from utils.theme import apply_theme

st.set_page_config(page_title="Kontak & Kolaborasi", page_icon="📞", layout="wide")
apply_theme()

EMAIL = "aalrasyidharun420@gmail.com"

st.markdown('<div class="section-label">Kontak</div>', unsafe_allow_html=True)
st.title("📞 Kontak & Kolaborasi")
st.markdown("""
Tertarik berdiskusi, berkolaborasi dalam riset lingkungan, atau pengembangan
aplikasi data spasial? Saya terbuka untuk kolaborasi riset, proyek WebGIS,
dan diskusi penginderaan jauh.
""")

col_c1, col_c2, col_c3 = st.columns(3)

with col_c1:
    with st.container(border=True):
        st.markdown("📧 **Email**")
        st.markdown(f"`{EMAIL}`")
with col_c2:
    with st.container(border=True):
        st.markdown("🐙 **GitHub**")
        st.markdown("[github.com/rrdaks23](https://github.com/rrdaks23)")
with col_c3:
    with st.container(border=True):
        st.markdown("💼 **LinkedIn**")
        st.markdown("[linkedin.com/in/harunalrasyid](https://linkedin.com)")

st.divider()

st.subheader("✉️ Mulai Percakapan")
st.markdown("Klik tombol di bawah — aplikasi email Anda akan terbuka dengan alamat saya sudah terisi.")

subjek = quote("Kolaborasi Riset / Geospasial — via Portofolio Streamlit")
isi = quote("Halo Harun,\n\nSaya menemukan portofolio Anda dan tertarik untuk berdiskusi tentang...\n\nSalam,\n[Nama Anda]")
st.link_button(
    "📨 Kirim Email ke Harun",
    f"mailto:{EMAIL}?subject={subjek}&body={isi}",
    type="primary",
)

st.caption("© 2026 Harun Al Rasyid • Dibangun dengan Python & Streamlit.")