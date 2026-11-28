"""
Language helper for ClaimSaathi AI.

Adds a sidebar language selector and provides t(key) to look up
translated text with automatic fallback to English.
"""

import json
from pathlib import Path
import streamlit as st

I18N_DIR = Path(__file__).resolve().parents[1] / "i18n"

LANGUAGES = {
    "English": "en",
    "हिन्दी": "hi",
    "தமிழ்": "ta",
    "తెలుగు": "te",
}


def _load_translations(lang_code: str) -> dict:
    """Load a translation JSON file by language code."""
    file_path = I18N_DIR / f"{lang_code}.json"
    if not file_path.exists():
        return {}
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def language_selector() -> str:
    """Show the language selector in the sidebar and save the choice in session_state."""
    if "language" not in st.session_state:
        st.session_state["language"] = "English"

    options = list(LANGUAGES.keys())
    current = st.session_state["language"]
    index = options.index(current) if current in options else 0

    chosen = st.sidebar.selectbox(
        "🌐 Language / भाषा / மொழி / భాష",
        options=options,
        index=index,
    )
    st.session_state["language"] = chosen
    return chosen


def t(key: str) -> str:
    """Return translated text for the selected language, falling back to English."""
    lang_name = st.session_state.get("language", "English")
    lang_code = LANGUAGES.get(lang_name, "en")

    translations = _load_translations(lang_code)
    if key in translations and translations[key]:
        return translations[key]

    if lang_code != "en":
        english = _load_translations("en")
        if key in english:
            return english[key]

    return key
