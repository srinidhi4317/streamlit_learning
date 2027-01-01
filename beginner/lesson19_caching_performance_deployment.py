import time
import streamlit as st
st.title("Caching demo")
@st.cache_data(ttl=60)
def load_data():
    time.sleep(2)
    return {"topics": ["Python", "Streamlit", "SQL"]}
if st.button("Load data"):
    start = time.perf_counter()
    st.write(load_data())
    st.success(f"Elapsed: {time.perf_counter() - start:.2f} seconds")
