import streamlit as st
import pandas as pd

st.set_page_config(page_title="Lesson 10 - Interactive Data Editing", page_icon="📝")
st.title("Lesson 10: Interactive Data Editing")
st.write("Edit the table, add rows, and review the updated data.")

initial_data = pd.DataFrame({
    "Name": ["Aarav", "Diya", "Kabir"],
    "Age": [20, 21, 19],
    "Course": ["Python", "Data Science", "Web Development"],
    "Completed": [True, False, True],
    "Progress": [80, 45, 100],
})

st.subheader("Student records")
edited_data = st.data_editor(
    initial_data,
    num_rows="dynamic",
    hide_index=True,
    column_config={
        "Name": st.column_config.TextColumn("Student name", required=True),
        "Age": st.column_config.NumberColumn("Age", min_value=1, max_value=100, step=1),
        "Course": st.column_config.SelectboxColumn(
            "Course",
            options=["Python", "Data Science", "Web Development"],
        ),
        "Completed": st.column_config.CheckboxColumn("Completed"),
        "Progress": st.column_config.ProgressColumn(
            "Progress (%)", min_value=0, max_value=100, format="%d%%"
        ),
    },
)

st.subheader("Updated data")
st.dataframe(edited_data, use_container_width=True, hide_index=True)
st.metric("Number of students", len(edited_data))

st.info(
    "Changes are available in this app run. This example does not save them "
    "permanently to a file or database."
)
