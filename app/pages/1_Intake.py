import streamlit as st

# ---------- Page config ----------
st.set_page_config(
    page_title="Health Insurance — ClaimSaathi AI",
    page_icon="🏥",
    layout="wide",
)

# ---------- Header ----------
st.title("🏥 Start your health insurance claim")
st.write(
    "Answer a few quick questions so we know what kind of claim you are making. "
    "Nothing is saved or sent yet."
)

st.divider()

# ---------- Form ----------
policyholder = st.radio(
    "Who is the policyholder?",
    options=["Myself", "Parent", "Spouse", "Child", "Other"],
    horizontal=True,
)

claim_type = st.radio(
    "Type of claim",
    options=[
        "Hospitalisation",
        "Day-care procedure",
        "Pre or post hospitalisation",
        "Not sure",
    ],
)

language = st.selectbox(
    "Preferred language",
    options=["English", "हिन्दी", "தமிழ்", "తెలుగు"],
)

st.divider()

# ---------- Continue button ----------
if st.button("Continue →", type="primary", use_container_width=True):
    st.switch_page("pages/2_Upload.py")

# ---------- Back link ----------
st.page_link("main.py", label="← Back to home", icon="🏠")
