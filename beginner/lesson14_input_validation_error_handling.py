import streamlit as st
st.title("Input validation")
with st.form("registration"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    age = st.number_input("Age", min_value=0, max_value=120, value=18)
    submitted = st.form_submit_button("Validate")
if submitted:
    errors = []
    if not name.strip():
        errors.append("Name cannot be empty.")
    if "@" not in email or "." not in email.split("@")[-1]:
        errors.append("Enter a valid-looking email.")
    if age < 18:
        errors.append("You must be at least 18.")
    if errors:
        for error in errors:
            st.error(error)
    else:
        st.success(f"Welcome, {name.strip()}!")
