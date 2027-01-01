import streamlit as st
st.set_page_config(page_title="Styling", layout="wide")
st.markdown("""
<style>
.title {font-size: 2.4rem; font-weight: 750; color: #7651a8;}
.card {padding: 1.2rem; border: 1px solid #e4d9f2;
       border-radius: 14px; background: #fbf8ff;}
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="title">My Styled App</div>', unsafe_allow_html=True)
left, right = st.columns(2)
with left:
    st.markdown('<div class="card"><h3>Learn</h3><p>One feature at a time.</p></div>', unsafe_allow_html=True)
with right:
    st.markdown('<div class="card"><h3>Practise</h3><p>Change the styles.</p></div>', unsafe_allow_html=True)
