# Lesson 9 — Charts and Visualization

## 1. Why charts?
Charts make patterns, comparisons and trends easier to understand than raw tables.

## 2. Streamlit built-in charts
Streamlit provides simple chart functions:

```python
import streamlit as st
import pandas as pd

data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr"],
    "Sales": [20, 35, 30, 50],
    "Expenses": [12, 18, 22, 28]
}).set_index("Month")

st.line_chart(data)
st.bar_chart(data)
st.area_chart(data)
st.scatter_chart(data.reset_index(), x="Sales", y="Expenses")
```

- `st.line_chart()`: trends over an ordered axis.
- `st.bar_chart()`: comparisons.
- `st.area_chart()`: trends with filled areas.
- `st.scatter_chart()`: relationships between numerical variables.

## 3. Histograms with Matplotlib
A histogram groups numerical values into bins to show their distribution. Streamlit does not provide a dedicated simple `st.histogram()` function, so a plotting library can be used.

```python
import matplotlib.pyplot as plt

scores = [45, 55, 60, 65, 70, 72, 75, 80, 85, 90]
fig, ax = plt.subplots()
ax.hist(scores, bins=5)
ax.set_title("Score distribution")
ax.set_xlabel("Score")
ax.set_ylabel("Number of students")
st.pyplot(fig)
```

## 4. Interactive charts with Plotly
Plotly Express can create interactive charts.

```python
import plotly.express as px

fig = px.scatter(data.reset_index(), x="Sales", y="Expenses",
                 title="Sales vs expenses")
st.plotly_chart(fig)
```

## 5. Choosing a chart
- Use a line chart for trends over time.
- Use a bar chart to compare categories.
- Use a histogram to inspect a numerical distribution.
- Use a scatter plot to explore relationships between two numerical variables.

## Where these are used
Charts are common in ML dashboards for comparing model performance, viewing feature distributions and exploring relationships in datasets.

## Practice
Build a student-performance dashboard with a line chart of monthly progress, a bar chart comparing subjects, a histogram of marks using Matplotlib and a Plotly scatter plot.
