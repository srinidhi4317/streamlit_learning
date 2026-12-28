import streamlit as st

st.set_page_config(page_title="Lesson 11 - Session State", page_icon="🔄")
st.title("Lesson 11: Session State and Dynamic Updates")
st.write("Session State keeps values available across Streamlit reruns for a user session.")

# Initialize the value once, before using it.
if "count" not in st.session_state:
    st.session_state.count = 0

if "name" not in st.session_state:
    st.session_state.name = ""

def increase():
    st.session_state.count += 1

def decrease():
    st.session_state.count -= 1

def reset():
    st.session_state.count = 0

st.subheader("Counter")
st.metric("Current count", st.session_state.count)

col1, col2, col3 = st.columns(3)
with col1:
    st.button("Increase", on_click=increase, use_container_width=True)
with col2:
    st.button("Decrease", on_click=decrease, use_container_width=True)
with col3:
    st.button("Reset", on_click=reset, use_container_width=True)

st.divider()
st.subheader("Remember a name")
st.text_input("Enter your name", key="name")
if st.session_state.name:
    st.success(f"Hello, {st.session_state.name}!")

st.caption(
    "Session State lasts for the current user session. It is not permanent "
    "database storage and may be cleared when the session ends."
)
