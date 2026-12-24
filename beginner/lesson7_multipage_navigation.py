# This file demonstrates Streamlit's programmatic page navigation.
# Create the three page files shown below before running this file.

import streamlit as st

home = st.Page("pages/home.py", title="Home", icon="🏠", default=True)
dashboard = st.Page("pages/dashboard.py", title="Dashboard", icon="📊")
about = st.Page("pages/about.py", title="About", icon="ℹ️")

navigation = st.navigation([home, dashboard, about])
navigation.run()

# Suggested project structure:
#
# streamlit_project/
# ├── app.py                 <- save this code as app.py
# └── pages/
#     ├── home.py
#     ├── dashboard.py
#     └── about.py
#
# Run: streamlit run app.py
