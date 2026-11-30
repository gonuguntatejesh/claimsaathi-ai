import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[2])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import uuid
import streamlit as st
from app.components.language import language_selector, t
from core.documents.chunker import chunk_pages
from core.documents.pdf_reader import extract_pages
from core.rag.embedder import embed_texts
from core.rag.vector_store import add_chunks, delete_claim

# ---------- Page config ----------
st.set_page_config(
    page_title=f"{t('upload_heading')} — {t('app_title')}",
    page_icon="📄",
    layout="wide",
)

# ---------- Language selector ----------
language_selector()

# ---------- Header ----------
st.title(f"📄 {t('upload_heading')}")
st.write(t("upload_note"))

st.divider()

# ---------- Stable internal document type keys ----------
DOC_TYPE_KEYS = [
    "policy",
    "hospital_bill",
    "discharge_summary",
    "doctor_prescription",
    "id_proof",
    "claim_form",
    "rejection_letter",
    "other",
]

# ---------- File uploader ----------
uploaded_files = st.file_uploader(
    t("upload_choose_files"),
    type=["pdf", "jpg", "png"],
    accept_multiple_files=True,
)

# ---------- Label each file and show summary ----------
if uploaded_files:
    st.divider()
    st.markdown(f"### {t('upload_files_heading')}")

    # Keep track of chosen labels in session_state (no file contents saved to disk)
    saved_labels = st.session_state.get("upload_labels", {})
    file_labels = {}

    for i, file in enumerate(uploaded_files):
        col_name, col_type = st.columns([3, 2])

        # Show file name and size
        size_kb = round(file.size / 1024, 1)
        with col_name:
            st.markdown(f"**{file.name}** — {size_kb} KB")

        # Dropdown to pick document type (stores stable key, displays translated label)
        default_label = saved_labels.get(file.name, DOC_TYPE_KEYS[0])
        default_index = DOC_TYPE_KEYS.index(default_label) if default_label in DOC_TYPE_KEYS else 0
        with col_type:
            label = st.selectbox(
                t("upload_doc_type_label"),
                options=DOC_TYPE_KEYS,
                format_func=lambda k: t(f"doc_{k}"),
                index=default_index,
                key=f"doc_type_{file.name}_{i}",
                label_visibility="collapsed",
            )
            file_labels[file.name] = label

        # ----- PDF text preview -----
        if file.name.lower().endswith(".pdf"):
            try:
                raw_bytes = file.read()
                file.seek(0)  # Rewind so the file can be read again later
                pages = extract_pages(raw_bytes)

                st.markdown(f"#### {t('upload_preview_text')}")
                for page in pages:
                    with st.expander(f"{t('page_label')} {page['page_number']}", expanded=False):
                        if page["has_text"]:
                            st.text(page["text"])
                        else:
                            st.info(t("upload_no_text"))

                chunks = chunk_pages(pages, file.name)
                st.write(f"**{t('upload_chunks_created')}** {len(chunks)}")
                with st.expander(t("upload_preview_chunks"), expanded=False):
                    if chunks:
                        for chunk in chunks[:5]:
                            st.markdown(
                                f"**{t('chunk_label')} {chunk['chunk_id']}** — "
                                f"{t('source_label')} `{chunk['source']}` | "
                                f"{t('page_label')} {chunk['page_number']}"
                            )
                            st.text(chunk["text"])
                            st.divider()
                    else:
                        st.info(t("upload_no_chunks"))

            except ValueError as e:
                st.error(f"⚠️ {e}")

        # ----- Image files (JPG/PNG) -----
        elif file.name.lower().endswith((".jpg", ".jpeg", ".png")):
            st.caption(f"🖼️ {t('upload_image_note')}")

    # Save file name -> stable document type key in session_state
    st.session_state["upload_labels"] = file_labels

    # ---------- Summary ----------
    st.divider()
    st.markdown(f"### {t('upload_summary')}")
    for name, label in file_labels.items():
        st.write(f"- **{name}** → {t(f'doc_{label}')}")

    # ---------- Analyse / Index button ----------
    st.divider()
    if st.button(f"{t('analyse_button')} →", type="primary", use_container_width=True):
        # Generate a claim_id if not already set
        if "claim_id" not in st.session_state:
            st.session_state["claim_id"] = "claim_" + uuid.uuid4().hex[:12]
        claim_id = st.session_state["claim_id"]

        progress = st.progress(0, text=t("indexing_documents"))
        all_chunks = []
        total_files = len(uploaded_files)

        # Step 1: Extract and chunk all PDFs
        for idx, file in enumerate(uploaded_files):
            if not file.name.lower().endswith(".pdf"):
                continue

            progress.progress(
                int((idx / total_files) * 40),
                text=f"{t('extracting_from')} {file.name}...",
            )
            raw_bytes = file.read()
            file.seek(0)

            try:
                pages = extract_pages(raw_bytes)
                chunks = chunk_pages(pages, file.name)
                doc_type = file_labels.get(file.name, "other")
                for c in chunks:
                    c["document_type"] = doc_type
                all_chunks.extend(chunks)
            except ValueError as e:
                st.warning(f"⚠️ {file.name}: {e}")

        if not all_chunks:
            progress.empty()
            st.warning(t("no_text_chunks"))
        else:
            # Step 2: Embed all chunks
            progress.progress(50, text=t("creating_embeddings"))
            texts_to_embed = [c["text"] for c in all_chunks]
            embeddings = embed_texts(texts_to_embed)

            # Step 3: Clear old chunks for this claim and store the new ones
            progress.progress(80, text=t("storing_chunks"))
            delete_claim(claim_id)
            stored = add_chunks(claim_id, all_chunks, embeddings)

            progress.progress(100, text=t("indexing_complete"))
            st.success(f"✅ {t('indexing_complete')} — {stored} {t('chunks_stored')}")
            st.session_state["indexed"] = True

    # ---------- Delete my data ----------
    if st.session_state.get("indexed"):
        st.divider()
        if st.button(f"🗑️ {t('delete_my_data')}", use_container_width=True):
            claim_id = st.session_state.get("claim_id")
            if claim_id:
                delete_claim(claim_id)
            st.session_state.pop("claim_id", None)
            st.session_state.pop("indexed", None)
            st.session_state.pop("upload_labels", None)
            st.session_state.pop("chat_history", None)
            st.success(t("data_deleted"))

else:
    st.info(f"👆 {t('upload_empty_prompt')}")

# ---------- Back link ----------
st.page_link("pages/1_Intake.py", label=f"← {t('back_to_intake')}", icon="🏥")
