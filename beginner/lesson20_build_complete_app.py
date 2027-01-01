import streamlit as st
import pandas as pd
st.title("Mini Task Tracker")
if "tasks" not in st.session_state:
    st.session_state.tasks = []
with st.form("add_task", clear_on_submit=True):
    name = st.text_input("Task")
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])
    submitted = st.form_submit_button("Add task")
    if submitted:
        if name.strip():
            st.session_state.tasks.append({"Task": name.strip(), "Priority": priority, "Done": False})
        else:
            st.warning("Enter a task name.")
if st.session_state.tasks:
    edited = st.data_editor(pd.DataFrame(st.session_state.tasks), hide_index=True, use_container_width=True)
    st.session_state.tasks = edited.to_dict("records")
    done = sum(bool(item["Done"]) for item in st.session_state.tasks)
    st.progress(done / len(st.session_state.tasks))
    st.caption(f"{done} of {len(st.session_state.tasks)} completed")
