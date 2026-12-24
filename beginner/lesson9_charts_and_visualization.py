import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(page_title="Charts and Visualization", layout="wide")
st.title("Lesson 9: Charts and Visualization")

data = {
    "Student": ["Asha", "Ravi", "John", "Priya", "Sam"],
    "Maths": [85, 70, 90, 95, 65],
    "Science": [80, 75, 85, 90, 70],
}
df = pd.DataFrame(data)

# Built-in Streamlit charts
st.subheader("Bar chart: Maths marks")
st.bar_chart(df, x="Student", y="Maths")

st.subheader("Line chart: Science marks")
st.line_chart(df, x="Student", y="Science")

st.subheader("Area chart: Science marks")
st.area_chart(df, x="Student", y="Science")

st.subheader("Scatter chart: Maths vs Science")
st.scatter_chart(df, x="Maths", y="Science")

# Matplotlib histogram
st.subheader("Histogram: Maths marks")
fig, ax = plt.subplots()
ax.hist(df["Maths"], bins=5)
ax.set_title("Distribution of Maths Marks")
ax.set_xlabel("Marks")
ax.set_ylabel("Number of students")
st.pyplot(fig)
plt.close(fig)

# Interactive Plotly scatter plot
st.subheader("Interactive Plotly scatter plot")
plot = px.scatter(
    df,
    x="Maths",
    y="Science",
    hover_name="Student",
    title="Maths vs Science",
)
st.plotly_chart(plot, use_container_width=True)

# Install dependencies if needed:
# python -m pip install pandas matplotlib plotly
