import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[2])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from app.components.language import language_selector, t

# ---------- Page config ----------
st.set_page_config(
    page_title=f"{t('cat_health')} — {t('app_title')}",
    page_icon="🏥",
    layout="wide",
)

# ---------- Language selector ----------
language_selector()

# ---------- Header ----------
st.title(f"🏥 {t('intake_heading')}")
st.write(t("intake_subtext"))

st.divider()

# ---------- Load saved session values ----------
saved_intake = st.session_state.get("intake", {})

POLICYHOLDER_KEYS = ["myself", "parent", "spouse", "child", "other"]
CLAIM_TYPE_KEYS = ["hospitalisation", "day_care", "pre_post", "not_sure"]
LANGUAGE_OPTIONS = ["English", "हिन्दी", "தமிழ்", "తెలుగు"]

saved_policyholder = saved_intake.get("policyholder", POLICYHOLDER_KEYS[0])
saved_claim_type = saved_intake.get("claim_type", CLAIM_TYPE_KEYS[0])
saved_language = st.session_state.get("language", saved_intake.get("language", "English"))

# ---------- Form ----------
policyholder = st.radio(
    t("q_policyholder"),
    options=POLICYHOLDER_KEYS,
    format_func=lambda k: t(f"ph_{k}"),
    index=POLICYHOLDER_KEYS.index(saved_policyholder)
    if saved_policyholder in POLICYHOLDER_KEYS
    else 0,
    horizontal=True,
)

claim_type = st.radio(
    t("q_claim_type"),
    options=CLAIM_TYPE_KEYS,
    format_func=lambda k: t(f"ct_{k}"),
    index=CLAIM_TYPE_KEYS.index(saved_claim_type)
    if saved_claim_type in CLAIM_TYPE_KEYS
    else 0,
)

language = st.selectbox(
    t("q_language"),
    options=LANGUAGE_OPTIONS,
    index=LANGUAGE_OPTIONS.index(saved_language)
    if saved_language in LANGUAGE_OPTIONS
    else 0,
)

# Save stable internal values in session_state
st.session_state["intake"] = {
    "policyholder": policyholder,
    "claim_type": claim_type,
    "language": language,
}
st.session_state["language"] = language

st.divider()

# ---------- Continue button ----------
if st.button(f"{t('continue')} →", type="primary", use_container_width=True):
    st.switch_page("pages/2_Upload.py")

# ---------- Back link ----------
st.page_link("main.py", label=f"← {t('back_to_home')}", icon="🏠")
