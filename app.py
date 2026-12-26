import streamlit as st

from utils.theme import apply_theme
from utils.i18n import t

st.set_page_config(
    page_title=t("page_title"),
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()

st.navigation([
    st.Page("home.py", title=t("nav_home"), icon="🌿", default=True),
    st.Page("pages/1_Riset_&_WebGIS.py", title=t("nav_research"), icon="🛰️"),
    st.Page("pages/2_Project_Lapangan.py", title=t("nav_field"), icon="🥾"),
    st.Page("pages/3_Pengalaman_&_riset.py", title=t("nav_exp"), icon="🌍"),
    st.Page("pages/4_Kontak.py", title=t("nav_contact"), icon="📞"),
]).run()