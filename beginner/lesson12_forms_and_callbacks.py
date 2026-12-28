import streamlit as st

st.set_page_config(page_title="Forms and Callbacks", page_icon="📝", layout="wide")

st.title("Forms and Callbacks")

# Keep submitted applications for the current user session.
if "applications" not in st.session_state:
    st.session_state.applications = []

st.subheader("Internship application")

with st.form("internship_application"):
    name = st.text_input("Candidate name")
    email = st.text_input("Email address")
    college = st.text_input("College name")
    domain = st.selectbox(
        "Internship domain",
        ["AI/ML", "Web Development", "Data Science"],
    )
    experience = st.selectbox(
        "Experience level",
        ["Beginner", "Intermediate", "Advanced"],
    )

    submitted = st.form_submit_button("Submit application")

if submitted:
    # Basic validation for demonstration. Use a proper email validator
    # in production applications.
    if not name.strip():
        st.error("Please enter your name.")
    elif "@" not in email or "." not in email.split("@")[-1]:
        st.error("Please enter a valid email address.")
    elif not college.strip():
        st.error("Please enter your college name.")
    else:
        application = {
            "Name": name.strip(),
            "Email": email.strip(),
            "College": college.strip(),
            "Domain": domain,
            "Experience": experience,
        }
        st.session_state.applications.append(application)
        st.success("Application submitted successfully!")

st.subheader("Submitted applications")

if st.session_state.applications:
    st.dataframe(st.session_state.applications, use_container_width=True)
    st.metric("Total applications", len(st.session_state.applications))
else:
    st.info("No applications submitted yet.")

st.divider()
st.subheader("Callback example")

if "count" not in st.session_state:
    st.session_state.count = 0


def increase_count():
    """Callback that runs when the button is clicked."""
    st.session_state.count += 1


def reset_count():
    """Callback that resets the counter."""
    st.session_state.count = 0


left, right = st.columns(2)
with left:
    st.button("Increase", on_click=increase_count, use_container_width=True)
with right:
    st.button("Reset", on_click=reset_count, use_container_width=True)

st.metric("Current count", st.session_state.count)
