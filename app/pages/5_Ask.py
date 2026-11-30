import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[2])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
from app.components.language import language_selector, t
from core.rag.answer import answer_question

# ---------- Page config ----------
st.set_page_config(
    page_title=f"{t('ask_heading')} — {t('app_title')}",
    page_icon="💬",
    layout="wide",
)

# ---------- Language selector ----------
language_selector()

# ---------- Header ----------
st.title(f"💬 {t('ask_heading')}")

# ---------- Check if documents are indexed ----------
claim_id = st.session_state.get("claim_id")
indexed = st.session_state.get("indexed", False)

if not claim_id or not indexed:
    st.warning(t("ask_no_docs_yet"))
    st.page_link("pages/2_Upload.py", label=f"→ {t('upload_heading')}", icon="📄")
else:
    # ---------- Chat history ----------
    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    # Display existing messages
    for msg in st.session_state["chat_history"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and msg.get("citations"):
                with st.expander(f"📎 {t('ask_sources_heading')} ({len(msg['citations'])})"):
                    for cit in msg["citations"]:
                        st.markdown(
                            f"**{cit['source']}** — {t('page_label')} {cit['page_number']}"
                        )
                        st.text(cit["text"][:500])
                        st.divider()

    # ---------- Question input ----------
    question = st.chat_input(t("ask_input_placeholder"))

    if question:
        # Show user message
        st.session_state["chat_history"].append({
            "role": "user",
            "content": question,
        })
        with st.chat_message("user"):
            st.markdown(question)

        # Get answer
        with st.chat_message("assistant"):
            with st.spinner(t("ask_thinking")):
                language = st.session_state.get("language", "English")
                result = answer_question(claim_id, question, language)

            if result["found"]:
                st.markdown(result["answer"])
                if result["citations"]:
                    with st.expander(
                        f"📎 {t('ask_sources_heading')} ({len(result['citations'])})"
                    ):
                        for cit in result["citations"]:
                            st.markdown(
                                f"**{cit['source']}** — "
                                f"{t('page_label')} {cit['page_number']}"
                            )
                            st.text(cit["text"][:500])
                            st.divider()

                st.session_state["chat_history"].append({
                    "role": "assistant",
                    "content": result["answer"],
                    "citations": result["citations"],
                })
            else:
                not_found_msg = t("ask_not_found_msg")
                st.info(not_found_msg)
                st.session_state["chat_history"].append({
                    "role": "assistant",
                    "content": not_found_msg,
                    "citations": [],
                })

# ---------- Mic placeholder ----------
st.divider()
st.button(f"🎙️ {t('voice_coming_soon')}", disabled=True)
