import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[2])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from app.components.language import language_selector, t

st.set_page_config(
    page_title=f"{t('action_plan_heading')} — {t('app_title')}",
    page_icon="📋",
    layout="wide",
)

language_selector()

st.title(f"📋 {t('action_plan_heading')}")
st.info(t("coming_later_phase"))
