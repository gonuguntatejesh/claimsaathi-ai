import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[2])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from app.components.language import language_selector, t

# ---------- Page config ----------
st.set_page_config(
    page_title="Health Insurance — ClaimSaathi AI",
    page_icon="🏥",
    layout="wide",
)

# ---------- Language selector ----------
language_selector()

# ---------- Header ----------
st.title(f"🏥 {t('intake_heading')}")
st.write(
    "Answer a few quick questions so we know what kind of claim you are making. "
    "Your answers are remembered only for this session."
)

st.divider()

# ---------- Load saved session values ----------
saved_intake = st.session_state.get("intake", {})

POLICYHOLDER_OPTIONS = ["Myself", "Parent", "Spouse", "Child", "Other"]
CLAIM_TYPE_OPTIONS = [
    "Hospitalisation",
    "Day-care procedure",
    "Pre or post hospitalisation",
    "Not sure",
]
LANGUAGE_OPTIONS = ["English", "हिन्दी", "தமிழ்", "తెలుగు"]

saved_policyholder = saved_intake.get("policyholder", POLICYHOLDER_OPTIONS[0])
saved_claim_type = saved_intake.get("claim_type", CLAIM_TYPE_OPTIONS[0])
saved_language = st.session_state.get("language", saved_intake.get("language", "English"))

# ---------- Form ----------
policyholder = st.radio(
    "Who is the policyholder?",
    options=POLICYHOLDER_OPTIONS,
    index=POLICYHOLDER_OPTIONS.index(saved_policyholder)
    if saved_policyholder in POLICYHOLDER_OPTIONS
    else 0,
    horizontal=True,
)

claim_type = st.radio(
    "Type of claim",
    options=CLAIM_TYPE_OPTIONS,
    index=CLAIM_TYPE_OPTIONS.index(saved_claim_type)
    if saved_claim_type in CLAIM_TYPE_OPTIONS
    else 0,
)

language = st.selectbox(
    "Preferred language",
    options=LANGUAGE_OPTIONS,
    index=LANGUAGE_OPTIONS.index(saved_language)
    if saved_language in LANGUAGE_OPTIONS
    else 0,
)

# Save answers in session_state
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
st.page_link("main.py", label="← Back to home", icon="🏠")
