import streamlit as st
st.title("Prepare an AI prompt")
task = st.selectbox("Task", ["Improve a resume bullet", "Suggest interview questions"])
text = st.text_area("Enter text or a role")
if st.button("Prepare prompt"):
    if not text.strip():
        st.warning("Enter some text first.")
    elif task == "Improve a resume bullet":
        st.code("Rewrite clearly and truthfully; do not invent metrics: " + text.strip())
    else:
        st.code("Suggest five beginner-friendly interview questions for: " + text.strip())
    st.info("This lesson previews a prompt; it does not call an AI service.")
