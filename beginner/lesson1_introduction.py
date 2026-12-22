import streamlit as st

st.set_page_config(page_title="My First Streamlit App", page_icon="🌱")

st.title("My First Streamlit App")
st.header("Learning Streamlit")
st.subheader("Lesson 1: Introduction")

st.write("Streamlit helps us create interactive web apps using Python.")
st.text("This is plain text.")
st.caption("This is a small caption.")
st.markdown("**I am learning Streamlit step by step.**")

st.info("This is an information message.")
st.success("My first app is running!")
st.warning("This is a warning message.")
st.error("This is an example error message.")
