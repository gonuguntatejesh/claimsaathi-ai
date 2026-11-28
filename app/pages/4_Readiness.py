import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[2])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from app.components.language import language_selector

st.set_page_config(
    page_title="Readiness — ClaimSaathi AI",
    page_icon="✅",
    layout="wide",
)

language_selector()

st.title("✅ Claim Readiness Check")
st.info("Coming in a later phase.")
