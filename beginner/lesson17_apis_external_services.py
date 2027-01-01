import streamlit as st
import requests
st.title("API example")
post_id = st.number_input("Post ID", min_value=1, max_value=100, value=1)
if st.button("Fetch post"):
    try:
        response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}", timeout=10)
        response.raise_for_status()
        post = response.json()
        st.subheader(post["title"])
        st.write(post["body"])
    except requests.exceptions.RequestException as error:
        st.error(f"Request failed: {error}")
