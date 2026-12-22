import streamlit as st

st.title("Student Profile")

name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=1, max_value=100, value=18, step=1)
about = st.text_area("Tell me about yourself")

if st.button("Submit Profile"):
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("About:", about)
