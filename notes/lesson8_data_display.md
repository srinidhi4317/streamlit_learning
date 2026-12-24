# Lesson 8 — Displaying Data in Streamlit

## 1. st.write()
`st.write()` is a flexible function for displaying text, numbers, lists, dictionaries and many other Python objects.

```python
import streamlit as st

st.write("Welcome!")
st.write([10, 20, 30])
st.write({"name": "Asha", "score": 90})
```

## 2. DataFrames
A DataFrame is a table-like data structure commonly created with Pandas.

```python
import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Maya"],
    "Score": [90, 82, 95]
}
df = pd.DataFrame(data)
```

## 3. st.dataframe() and st.table()
- `st.dataframe(df)` displays an interactive table.
- `st.table(df)` displays a static table.

```python
st.dataframe(df)
st.table(df)
```

## 4. Metrics
Use `st.metric()` to highlight an important value, optionally with a delta.

```python
st.metric("Average score", "89%", "+4%")
```

## 5. JSON
Use `st.json()` to display nested dictionary/list data in an expandable JSON view.

```python
student = {"name": "Asha", "marks": {"maths": 90, "science": 88}}
st.json(student)
```

## Where these are used
These components are useful for showing model results, student records, job listings, profile information and dashboard summaries.

## Practice
Create a small student-results dashboard that displays a DataFrame, a static table, two metrics and a nested JSON student profile.

## Note
This lesson uses Pandas to create a DataFrame. It introduces how Streamlit displays tabular data; it does not mean Pandas has been fully covered.
