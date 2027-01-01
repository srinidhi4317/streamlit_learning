import streamlit as st
import pandas as pd
from io import BytesIO
st.title("File upload and download")
uploaded = st.file_uploader("Choose a CSV", type=["csv"])
if uploaded:
    try:
        df = pd.read_csv(uploaded)
        st.dataframe(df, use_container_width=True)
        output = BytesIO()
        df.drop_duplicates().to_csv(output, index=False)
        st.download_button("Download cleaned CSV", output.getvalue(), "cleaned.csv", "text/csv")
    except Exception as error:
        st.error(f"Could not read file: {error}")
