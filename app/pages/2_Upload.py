import streamlit as st
from core.documents.chunker import chunk_pages
from core.documents.pdf_reader import extract_pages

# ---------- Page config ----------
st.set_page_config(
    page_title="Upload Documents — ClaimSaathi AI",
    page_icon="📄",
    layout="wide",
)

# ---------- Header ----------
st.title("📄 Upload your documents")
st.write(
    "Your files are used only to analyse your claim. "
    "They are not saved or sent anywhere. AI can make mistakes."
)

st.divider()

# ---------- Document type options ----------
DOC_TYPES = [
    "Policy",
    "Hospital bill",
    "Discharge summary",
    "Doctor prescription",
    "ID proof",
    "Claim form",
    "Rejection letter",
    "Other",
]

# ---------- File uploader ----------
uploaded_files = st.file_uploader(
    "Choose your files (PDF, JPG, or PNG)",
    type=["pdf", "jpg", "png"],
    accept_multiple_files=True,
)

# ---------- Label each file and show summary ----------
if uploaded_files:
    st.divider()
    st.markdown("### Your uploaded files")

    # Keep track of chosen labels so we can list them below
    file_labels = {}

    for i, file in enumerate(uploaded_files):
        col_name, col_type = st.columns([3, 2])

        # Show file name and size
        size_kb = round(file.size / 1024, 1)
        with col_name:
            st.markdown(f"**{file.name}** — {size_kb} KB")

        # Dropdown to pick document type
        with col_type:
            label = st.selectbox(
                "Document type",
                options=DOC_TYPES,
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

                st.markdown("#### Preview extracted text")
                for page in pages:
                    with st.expander(f"Page {page['page_number']}", expanded=False):
                        if page["has_text"]:
                            st.text(page["text"])
                        else:
                            st.info(
                                "No text found on this page. "
                                "It may be a scanned image (OCR comes later)."
                            )

                chunks = chunk_pages(pages, file.name)
                st.write(f"**Chunks created:** {len(chunks)}")
                with st.expander("Preview chunks", expanded=False):
                    if chunks:
                        for chunk in chunks[:5]:
                            st.markdown(
                                f"**Chunk {chunk['chunk_id']}** — "
                                f"Source: `{chunk['source']}` | Page {chunk['page_number']}"
                            )
                            st.text(chunk["text"])
                            st.divider()
                    else:
                        st.info("No chunks created (no readable text found in this PDF).")

            except ValueError as e:
                st.error(f"⚠️ {e}")

        # ----- Image files (JPG/PNG) -----
        elif file.name.lower().endswith((".jpg", ".jpeg", ".png")):
            st.caption("🖼️ Image file — image analysis comes in a later phase.")

    # ---------- Summary ----------
    st.divider()
    st.markdown("### Summary")
    for name, label in file_labels.items():
        st.write(f"- **{name}** → {label}")

    # ---------- Analyse button ----------
    st.divider()
    if st.button("Analyse documents →", type="primary", use_container_width=True):
        st.info("📊 Analysis coming in the next phase.")

else:
    st.info("👆 Upload at least one file to continue.")

# ---------- Back link ----------
st.page_link("pages/1_Intake.py", label="← Back to intake", icon="🏥")
