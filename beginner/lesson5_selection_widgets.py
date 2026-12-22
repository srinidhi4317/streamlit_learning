import streamlit as st

st.title("Job Preferences")

role = st.selectbox(
    "Choose your preferred role",
    ["AI Engineer", "ML Engineer", "Full Stack Developer"]
)

work_mode = st.radio(
    "Preferred work mode",
    ["Remote", "On-site", "Hybrid"]
)

skills = st.multiselect(
    "Choose your skills",
    ["Python", "C++", "SQL", "Machine Learning", "HTML", "CSS"]
)

st.subheader("Your preferences")
st.write("Role:", role)
st.write("Work mode:", work_mode)
st.write("Skills:", skills)
