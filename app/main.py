import streamlit as st

# Set the browser tab title
st.set_page_config(page_title="ClaimSaathi AI")

# Show a big heading on the page
st.title("ClaimSaathi AI")

# Describe what the app does
st.write(
    "A multilingual AI-powered assistant that helps you understand insurance policies, "
    "claim requirements, missing documents, and possible rejection reasons."
)

# Show which insurance category is available
st.write("🏥 **Health Insurance** is the first supported category.")

# Show a disclaimer in a blue info box so it stands out
st.info(
    "⚠️ **Disclaimer:** This is guidance, not a decision. "
    "The insurer makes the final decision."
)
