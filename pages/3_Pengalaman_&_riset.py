import streamlit as st
import plotly.graph_objects as go

from utils.i18n import t
from utils.theme import is_dark

st.markdown(f'<div class="section-label">{t("exp_label")}</div>', unsafe_allow_html=True)
st.title(t("exp_title"))
st.markdown(t("exp_intro"))

with st.container(border=True):
    st.subheader(t("exp_rs_title"))
    st.markdown(t("exp_rs_body"))

st.divider()

# --- FIELD DATA ACQUISITION EXPERTISE ---
st.subheader(t("exp_field_title"))
f1, f2 = st.columns(2, gap="large")
f3, f4 = st.columns(2, gap="large")
for col, key in (
    (f1, "social"), (f2, "hydro"), (f3, "carbon"), (f4, "kta"),
):
    with col:
        with st.container(border=True):
            st.markdown(f"### {t(f'skill_{key}_title')}")
            st.markdown(t(f"skill_{key}_body"))

st.divider()

# --- SKILLS RADAR ---
st.subheader(t("exp_radar_title"))
st.caption(t("exp_radar_caption"))

categories = [t("radar_rs"), t("radar_ml"), t("radar_gis"), t("radar_hydro"), t("radar_field"), t("radar_web")]
values = [92, 85, 88, 84, 82, 78]
accent = "#52B788" if is_dark() else "#2D6A4F"
grid = "rgba(231,240,234,0.18)" if is_dark() else "rgba(22,36,29,0.15)"
text_color = "#E7F0EA" if is_dark() else "#16241D"

fig = go.Figure(go.Scatterpolar(
    r=values + values[:1],
    theta=categories + categories[:1],
    fill="toself",
    fillcolor="rgba(82,183,136,0.25)",
    line=dict(color=accent, width=2.5),
    marker=dict(size=7, color=accent),
    hovertemplate="%{theta}: %{r}<extra></extra>",
))
fig.update_layout(
    polar=dict(
        bgcolor="rgba(0,0,0,0)",
        radialaxis=dict(visible=True, range=[0, 100], gridcolor=grid, tickfont=dict(color=text_color, size=10)),
        angularaxis=dict(gridcolor=grid, tickfont=dict(color=text_color, size=12)),
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color=text_color),
    margin=dict(l=70, r=70, t=30, b=30),
    height=420,
    showlegend=False,
)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# --- WORKFLOW ---
st.subheader(t("exp_flow_title"))
s1, s2, s3, s4 = st.columns(4)
for col, i in ((s1, 1), (s2, 2), (s3, 3), (s4, 4)):
    with col:
        with st.container(border=True):
            st.markdown(t(f"flow{i}_t"))
            st.caption(t(f"flow{i}_b"))