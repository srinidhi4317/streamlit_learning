import streamlit as st

st.title("CareerPilot - Button Practice")

if st.button("Find Jobs"):
    st.success("Searching for suitable jobs...")

if st.button("Analyse Resume"):
    st.info("Resume analysis started.")

# Streamlit reruns the script from top to bottom
# when a user interacts with a widget.
