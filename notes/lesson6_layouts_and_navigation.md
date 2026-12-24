# Lesson 6 — Layouts and Navigation Widgets

## 1. Why layouts are useful
Layouts help arrange Streamlit components so an app is easier to read and use.

## 2. Columns
Use `st.columns()` to place elements side by side.

```python
import streamlit as st

left, right = st.columns(2)
with left:
    st.metric("Students", 120)
with right:
    st.metric("Average score", "82%")
```

## 3. Sidebar
Use `st.sidebar` for controls that should remain separate from the main content.

```python
subject = st.sidebar.selectbox("Choose a subject", ["Maths", "Science", "English"])
st.write("Selected subject:", subject)
```

## 4. Containers
Use `st.container()` to group related elements.

```python
with st.container():
    st.subheader("Student overview")
    st.write("Here are the student's results.")
```

## 5. Tabs, expanders and popovers
- `st.tabs()` separates content into tabbed sections.
- `st.expander()` hides details until the user opens the section.
- `st.popover()` opens a small popup containing controls or information.

```python
tab1, tab2 = st.tabs(["Overview", "Details"])
with tab1:
    st.write("Overview content")
with tab2:
    st.write("Detailed content")

with st.expander("Show explanation"):
    st.write("Additional information appears here.")

with st.popover("Filters"):
    st.checkbox("Show completed items")
```

## 6. Other layout helpers
- `st.divider()` adds a horizontal separator.
- `st.empty()` creates a placeholder that can be replaced or updated.

## Where these are used
These features are useful in dashboards, admin panels, analytics apps and projects such as CareerPilot, where filters can go in the sidebar and summary cards can be arranged in columns.

## Practice
Create a student dashboard with a sidebar subject selector, two metric columns, tabs for marks and attendance, and an expander for extra details.
