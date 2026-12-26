from urllib.parse import quote

import streamlit as st

from utils.i18n import t

EMAIL = "aalrasyidharun420@gmail.com"

st.markdown(f'<div class="section-label">{t("contact_label")}</div>', unsafe_allow_html=True)
st.title(t("contact_title"))
st.markdown(t("contact_intro"))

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

st.subheader(t("contact_start"))
st.markdown(t("contact_mailto_hint"))

subjek = quote(t("mailto_subject"))
isi = quote(t("mailto_body"))
st.link_button(
    t("contact_btn"),
    f"mailto:{EMAIL}?subject={subjek}&body={isi}",
    type="primary",
)

st.caption(t("footer"))