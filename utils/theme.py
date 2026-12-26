import streamlit as st

from utils.i18n import t, language_selector

LIGHT_VARS = """
    --bg: #F6F8F6;
    --surface: #FFFFFF;
    --text: #16241D;
    --muted: #5C6F64;
    --accent: #2D6A4F;
    --accent-2: #40916C;
    --border: rgba(22, 36, 29, 0.14);
    --chip-bg: rgba(45, 106, 79, 0.10);
    --glow: rgba(45, 106, 79, 0.16);
"""

DARK_VARS = """
    --bg: #0D1512;
    --surface: rgba(22, 33, 27, 0.72);
    --text: #E7F0EA;
    --muted: #9CB3A5;
    --accent: #52B788;
    --accent-2: #74C69D;
    --border: rgba(231, 240, 234, 0.14);
    --chip-bg: rgba(82, 183, 136, 0.14);
    --glow: rgba(82, 183, 136, 0.22);
"""

BASE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Sora:wght@600;700;800&display=swap');

html, body, .stApp, [data-testid="stMarkdownContainer"],
[data-testid="stMetricLabel"], [data-testid="stMetricValue"],
button, input, textarea, select {
    font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif !important;
}

.stApp { background: var(--bg); color: var(--text); }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] {
    background: var(--surface);
    border-right: 1px solid var(--border);
    backdrop-filter: blur(10px);
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] label, [data-testid="stSidebar"] p {
    color: var(--text) !important;
}

h1, h2, h3, h4 {
    font-family: 'Sora', 'Inter', sans-serif !important;
    color: var(--text) !important;
    letter-spacing: -0.02em;
}
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] td,
[data-testid="stMarkdownContainer"] th { color: var(--text); }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
    color: var(--muted) !important;
}
a, [data-testid="stMarkdownContainer"] a { color: var(--accent-2); }

/* --- Cards: glass surface + hover lift --- */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface);
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
    backdrop-filter: blur(10px);
    transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}
[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 24px var(--glow);
    border-color: var(--accent-2) !important;
}

[data-testid="stMetric"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 0.9rem 1.2rem;
    backdrop-filter: blur(10px);
    transition: transform .18s ease, box-shadow .18s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 24px var(--glow);
}
[data-testid="stMetricLabel"] p { color: var(--muted) !important; }
[data-testid="stMetricValue"] {
    color: var(--accent) !important;
    font-weight: 700;
    font-size: 1.55rem !important;
}

[data-testid="stExpander"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    backdrop-filter: blur(10px);
}

hr { border-color: var(--border) !important; }

.stButton > button, [data-testid="stLinkButton"] a,
[data-testid="stDownloadButton"] button, [data-testid="stFormSubmitButton"] button {
    border-radius: 10px !important;
    border: 1px solid var(--border) !important;
    font-weight: 600 !important;
    transition: all .15s ease;
}
.stButton > button[kind="primary"], [data-testid="stLinkButton"] a[kind="primary"] {
    background: linear-gradient(120deg, var(--accent), var(--accent-2)) !important;
    border-color: var(--accent) !important;
    color: #FFFFFF !important;
}
.stButton > button:hover, [data-testid="stLinkButton"] a:hover {
    border-color: var(--accent-2) !important;
    color: var(--accent-2) !important;
    transform: translateY(-1px);
    box-shadow: 0 4px 14px var(--glow);
}
.stButton > button[kind="primary"]:hover, [data-testid="stLinkButton"] a[kind="primary"]:hover {
    color: #FFFFFF !important;
    filter: brightness(1.08);
}

[data-baseweb="select"] > div, [data-baseweb="input"] {
    background: var(--surface) !important;
    border-color: var(--border) !important;
}

/* --- Hero: gradient + drifting contour lines --- */
.hero {
    position: relative;
    border-radius: 18px;
    padding: 2.6rem 2.4rem 2.2rem;
    margin-bottom: 1.4rem;
    overflow: hidden;
    background: linear-gradient(130deg, #081C15 0%, #1B4332 40%, #2D6A4F 78%, #1B4332 100%);
    background-size: 160% 160%;
    animation: hero-shift 18s ease-in-out infinite alternate;
    border: 1px solid rgba(255, 255, 255, 0.10);
}
.hero::before {
    content: '';
    position: absolute;
    inset: -60px;
    background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420' viewBox='0 0 420 420'%3E%3Cg fill='none' stroke='%23FFFFFF' stroke-opacity='0.09' stroke-width='1.3'%3E%3Cpath d='M0 60 Q105 15 210 60 T420 60'/%3E%3Cpath d='M0 110 Q105 65 210 110 T420 110'/%3E%3Cpath d='M0 160 Q105 115 210 160 T420 160'/%3E%3Cpath d='M0 210 Q105 165 210 210 T420 210'/%3E%3Cpath d='M0 260 Q105 215 210 260 T420 260'/%3E%3Cpath d='M0 310 Q105 265 210 310 T420 310'/%3E%3Cpath d='M0 360 Q105 315 210 360 T420 360'/%3E%3C/g%3E%3C/svg%3E");
    animation: contour-drift 60s linear infinite;
    pointer-events: none;
}
.hero > * { position: relative; z-index: 1; }
@keyframes contour-drift { from { transform: translateX(0); } to { transform: translateX(-420px); } }
@keyframes hero-shift { from { background-position: 0% 50%; } to { background-position: 100% 50%; } }

.hero, .hero * { color: #F2FBF5 !important; }
.hero-eyebrow {
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #95D5B2 !important;
    margin-bottom: 0.6rem;
}
.hero-title {
    font-family: 'Sora', 'Inter', sans-serif !important;
    font-size: 2.5rem;
    font-weight: 800;
    line-height: 1.12;
    margin: 0 0 0.55rem;
}
.hero-sub {
    font-size: 1.05rem;
    line-height: 1.55;
    max-width: 46rem;
    color: #D8F3DC !important;
    margin-bottom: 1.1rem;
}
.hero-badges { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.hero-badge {
    font-size: 0.8rem;
    font-weight: 600;
    padding: 0.28rem 0.8rem;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.22);
    transition: background .15s ease, transform .15s ease;
}
.hero-badge:hover { background: rgba(255, 255, 255, 0.22); transform: translateY(-1px); }

.chip {
    display: inline-block;
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--accent) !important;
    background: var(--chip-bg);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 0.25rem 0.85rem;
    margin: 0.15rem 0.2rem 0.15rem 0;
    transition: transform .15s ease, box-shadow .15s ease;
}
.chip:hover { transform: translateY(-2px); box-shadow: 0 4px 12px var(--glow); }

.section-label {
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--accent) !important;
    margin-bottom: 0.2rem;
}

/* --- Reveal-on-scroll (progressive enhancement) --- */
@supports (animation-timeline: view()) {
    [data-testid="stVerticalBlockBorderWrapper"], [data-testid="stMetric"] {
        animation: fade-up linear both;
        animation-timeline: view();
        animation-range: entry 0% entry 30%;
    }
    @keyframes fade-up {
        from { opacity: 0.2; transform: translateY(18px); }
        to { opacity: 1; transform: translateY(0); }
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}
</style>
"""


def theme_mode() -> str:
    return st.session_state.get("theme_mode", "auto")


def is_dark() -> bool:
    return theme_mode() == "dark"


def apply_theme() -> None:
    with st.sidebar:
        st.selectbox(
            t("theme_label"),
            ["auto", "light", "dark"],
            format_func=lambda v: t(f"theme_{v}"),
            key="theme_mode",
        )
        language_selector()

    mode = theme_mode()
    if mode == "light":
        vars_css = f":root {{ {LIGHT_VARS} }}"
    elif mode == "dark":
        vars_css = f":root {{ {DARK_VARS} }}"
    else:
        vars_css = (
            f":root {{ {LIGHT_VARS} }}\n"
            f"@media (prefers-color-scheme: dark) {{ :root {{ {DARK_VARS} }} }}"
        )
    st.markdown(f"<style>{vars_css}</style>" + BASE_CSS, unsafe_allow_html=True)