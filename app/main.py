import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[1])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from app.components.language import language_selector, t

# ---------- Page config ----------
st.set_page_config(
    page_title="ClaimSaathi AI",
    page_icon="🛡️",
    layout="wide",
)

# ---------- Language selector ----------
language_selector()

# ---------- Global CSS ----------
st.markdown("""
<style>
/* ---------- Hero ---------- */
.hero {
    background: linear-gradient(135deg, #0E7C86 0%, #E6F4F1 100%);
    border-radius: 16px;
    padding: 3rem 2rem;
    text-align: center;
    margin-bottom: 2rem;
}
.hero h1 {
    color: #FFFFFF;
    font-size: 2.8rem;
    margin-bottom: 0.3rem;
}
.hero .headline {
    color: #FFFFFF;
    font-size: 1.35rem;
    font-weight: 600;
    margin-bottom: 0.5rem;
}
.hero .subtext {
    color: #E6F4F1;
    font-size: 1.05rem;
}

/* ---------- Step cards ---------- */
.step-card {
    background-color: #E6F4F1;
    border-radius: 12px;
    padding: 1.5rem 1.2rem;
    text-align: center;
    min-height: 170px;
}
.step-number {
    background-color: #0E7C86;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 1.1rem;
    width: 36px;
    height: 36px;
    line-height: 36px;
    border-radius: 50%;
    display: inline-block;
    margin-bottom: 0.6rem;
}
.step-card h3 {
    color: #1F2933;
    margin-bottom: 0.3rem;
}
.step-card p {
    color: #3E4C59;
    font-size: 0.95rem;
}

/* ---------- Category cards ---------- */
.cat-card {
    border-radius: 12px;
    padding: 1.4rem 1rem;
    text-align: center;
    min-height: 150px;
}
.cat-card.active {
    background-color: #E6F4F1;
    border: 2px solid #0E7C86;
}
.cat-card.muted {
    background-color: #F0F0F0;
    border: 2px solid #E0E0E0;
    opacity: 0.6;
}
.cat-icon {
    font-size: 2.2rem;
    margin-bottom: 0.4rem;
}
.cat-card h4 {
    color: #1F2933;
    margin-bottom: 0.3rem;
}
.cat-badge-active {
    background-color: #0E7C86;
    color: #FFFFFF;
    font-size: 0.75rem;
    padding: 3px 10px;
    border-radius: 10px;
    display: inline-block;
}
.cat-badge-soon {
    background-color: #CCCCCC;
    color: #666666;
    font-size: 0.75rem;
    padding: 3px 10px;
    border-radius: 10px;
    display: inline-block;
}

/* ---------- Disclaimer ---------- */
.disclaimer {
    text-align: center;
    color: #7B8794;
    font-size: 0.9rem;
    margin-top: 2.5rem;
    padding: 1rem;
}
</style>
""", unsafe_allow_html=True)

# ---------- Hero section ----------
st.markdown(f"""
<div class="hero">
    <h1>🛡️ {t("app_title")}</h1>
    <p class="headline">{t("headline")}</p>
    <p class="subtext">
        Upload your documents, get a plain-language analysis of what is covered,
        what is missing, and what to do next — in English, Hindi, Tamil, or Telugu.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- How it works ----------
st.markdown(f"### {t('how_it_works')}")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="step-card">
        <div class="step-number">1</div>
        <h3>{t("upload")}</h3>
        <p>Upload your insurance policy, hospital bills, or claim documents.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="step-card">
        <div class="step-number">2</div>
        <h3>{t("analyse")}</h3>
        <p>AI reads your documents and checks them against claim requirements.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="step-card">
        <div class="step-number">3</div>
        <h3>{t("get_plan")}</h3>
        <p>See what is covered, what is missing, and get a step-by-step action plan.</p>
    </div>
    """, unsafe_allow_html=True)

# ---------- Insurance categories ----------
st.markdown(f"### {t('insurance_categories')}")

# Row 1
r1c1, r1c2, r1c3 = st.columns(3)

with r1c1:
    st.markdown(f"""
    <div class="cat-card active">
        <div class="cat-icon">🏥</div>
        <h4>{t("cat_health")}</h4>
        <span class="cat-badge-active">{t("available")}</span>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Start Health Claim →", use_container_width=True):
        st.switch_page("pages/1_Intake.py")

with r1c2:
    st.markdown(f"""
    <div class="cat-card muted">
        <div class="cat-icon">🚗</div>
        <h4>{t("cat_motor")}</h4>
        <span class="cat-badge-soon">{t("coming_soon")}</span>
    </div>
    """, unsafe_allow_html=True)

with r1c3:
    st.markdown(f"""
    <div class="cat-card muted">
        <div class="cat-icon">🧬</div>
        <h4>{t("cat_life")}</h4>
        <span class="cat-badge-soon">{t("coming_soon")}</span>
    </div>
    """, unsafe_allow_html=True)

# Row 2
r2c1, r2c2, r2c3 = st.columns(3)

with r2c1:
    st.markdown(f"""
    <div class="cat-card muted">
        <div class="cat-icon">✈️</div>
        <h4>{t("cat_travel")}</h4>
        <span class="cat-badge-soon">{t("coming_soon")}</span>
    </div>
    """, unsafe_allow_html=True)

with r2c2:
    st.markdown(f"""
    <div class="cat-card muted">
        <div class="cat-icon">🌾</div>
        <h4>{t("cat_crop")}</h4>
        <span class="cat-badge-soon">{t("coming_soon")}</span>
    </div>
    """, unsafe_allow_html=True)

with r2c3:
    st.markdown(f"""
    <div class="cat-card muted">
        <div class="cat-icon">🏠</div>
        <h4>{t("cat_home")}</h4>
        <span class="cat-badge-soon">{t("coming_soon")}</span>
    </div>
    """, unsafe_allow_html=True)

# ---------- Disclaimer ----------
st.markdown(f"""
<div class="disclaimer">
    ⚠️ <strong>Disclaimer:</strong> {t("disclaimer")}
</div>
""", unsafe_allow_html=True)
