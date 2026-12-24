import streamlit as st

st.set_page_config(page_title="Layouts and Navigation", layout="wide")
st.title("Lesson 6: Layouts and Navigation")

# 1. Columns
left, right = st.columns(2)
with left:
    st.subheader("Personal Details")
    st.write("Name: Srinidhi")
    st.write("Course: CSE")
with right:
    st.subheader("Learning Goals")
    st.write("Learn Streamlit")
    st.write("Build dashboards")

st.divider()

# 2. Sidebar
st.sidebar.title("Student Menu")
page = st.sidebar.selectbox("Choose a section", ["Home", "Profile", "Skills"])

# 3. Tabs
tab1, tab2, tab3 = st.tabs(["Home", "Academics", "Skills"])
with tab1:
    st.write("Welcome to the student dashboard!")
with tab2:
    st.write("Course: Computer Science")
    st.write("Year: 3")
with tab3:
    st.write("Python")
    st.write("C++")

# 4. Expander
with st.expander("Show more information"):
    st.write("An expander hides content until the user opens it.")

# 5. Popover
with st.popover("Settings"):
    show_message = st.checkbox("Show a message", value=True)
    if show_message:
        st.info("Settings are displayed inside a popover.")

# 6. Container and placeholder
with st.container():
    st.subheader("Selected section")
    st.write(page)

placeholder = st.empty()
placeholder.caption("This placeholder can be updated later.")
