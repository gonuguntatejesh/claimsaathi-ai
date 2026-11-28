import streamlit as st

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
