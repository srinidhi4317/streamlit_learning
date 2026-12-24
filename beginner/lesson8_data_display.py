import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data Display")
st.title("Lesson 8: Data Display")

# A dictionary stores the sample data.
students = {
    "Name": ["Asha", "Ravi", "John", "Priya"],
    "Marks": [85, 90, 78, 95],
    "Age": [20, 21, 22, 20],
}

# Convert the dictionary into a Pandas DataFrame.
df = pd.DataFrame(students)

# Display different Python data types.
st.subheader("Text, list and dictionary")
st.write("Welcome to the data display lesson.")
st.write(["Python", "C++", "Streamlit"])
st.write({"course": "CSE", "year": 3})

# Interactive dataframe and static table.
st.subheader("Interactive DataFrame")
st.dataframe(df, use_container_width=True)

st.subheader("Static table")
st.table(df)

# Metrics for important numbers.
col1, col2 = st.columns(2)
with col1:
    st.metric("Total students", len(df))
with col2:
    st.metric("Average marks", round(df["Marks"].mean(), 2))

# Display JSON-style data.
st.subheader("JSON data")
st.json({"course": "CSE", "students": len(df), "subjects": ["Maths", "Science"]})

# Install pandas if needed: python -m pip install pandas
