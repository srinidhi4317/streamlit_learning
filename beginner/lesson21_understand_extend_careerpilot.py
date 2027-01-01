import streamlit as st
st.title("Understand CareerPilot-lite")
layers = {
    "Streamlit UI": "Pages and components collect input and display results.",
    "Service layer": "Functions coordinate resume processing, job search, and matching.",
    "Database layer": "SQLAlchemy models and helpers store profiles and app data.",
    "Document processing": "PDF/DOCX readers extract and prepare text.",
    "AI / LLM layer": "Prompt and model code generates or analyzes text.",
}
for name, description in layers.items():
    with st.expander(name):
        st.write(description)
st.subheader("Reading checklist")
st.markdown("1. Start at app.py.\n2. Follow one UI action into its service function.\n3. Follow database, document, or LLM helpers.\n4. Trace the result back to the UI.\n5. Make one small change and test it.")
