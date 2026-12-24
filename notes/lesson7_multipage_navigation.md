# Lesson 7 — Multipage Navigation

## 1. Why multipage apps?
A multipage app divides a large application into smaller pages, such as Home, Dashboard, Profile and Settings.

## 2. The pages folder approach
A simple Streamlit project can use a main script and a folder named `pages`.

```text
my_app/
├── app.py
└── pages/
    ├── 1_Dashboard.py
    ├── 2_Profile.py
    └── 3_Settings.py
```

Run the main file:

```bash
streamlit run app.py
```

## 3. Programmatic navigation
Streamlit also supports explicit navigation with `st.Page()` and `st.navigation()`.

```python
import streamlit as st

def home():
    st.title("Home")

def dashboard():
    st.title("Dashboard")

home_page = st.Page(home, title="Home", icon="🏠")
dashboard_page = st.Page(dashboard, title="Dashboard", icon="📊")

navigation = st.navigation([home_page, dashboard_page])
navigation.run()
```

- `st.Page()` defines a page.
- `st.navigation()` creates the navigation menu.
- `navigation.run()` runs the selected page.

## Where this is used
Multipage navigation is useful when an app has separate workflows. For example, CareerPilot could have pages for a profile, resume, job search and application tracking.

## Practice
Create a small app with Home, Dashboard and About pages. Try both the pages-folder approach and programmatic navigation.
