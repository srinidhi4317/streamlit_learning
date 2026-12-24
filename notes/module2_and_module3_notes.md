# Streamlit Notes — Modules 2 and 3

## Module 2: Layouts and Navigation

### Layouts
- `st.columns(n)`: divides the available horizontal space into columns.
- `st.container()`: groups elements together.
- `st.sidebar`: places widgets and content in the sidebar.
- `st.divider()`: displays a horizontal separator.
- `st.empty()`: creates a placeholder that can be replaced or updated.

### Organizing content
- `st.tabs([...])`: creates tab sections; use `with tab:` to add content.
- `st.expander("Title")`: creates a section that can be expanded or collapsed.
- `st.popover("Title")`: displays content in a popup when clicked.

### Multipage apps
Two common approaches:
1. The simple `pages/` directory convention: place page scripts in a folder named `pages` next to the main app.
2. Programmatic navigation: define pages with `st.Page()`, create navigation with `st.navigation()`, and execute it with `navigation.run()`.

Example structure:

```text
my_app/
├── app.py
└── pages/
    ├── home.py
    ├── dashboard.py
    └── about.py
```

Run the main script with `streamlit run app.py`.

## Module 3: Data Display and Visualization

### Displaying data
- `st.write(value)`: flexible display for text and many Python objects.
- `st.dataframe(df)`: interactive dataframe display.
- `st.table(df)`: static table display.
- `st.metric(label, value, delta)`: displays a key metric and optional change.
- `st.json(data)`: displays JSON-compatible data.

A Pandas DataFrame is a tabular data structure. Create one from a dictionary with `pd.DataFrame(data)`.

### Built-in charts
- `st.line_chart()`: trends or changes across an ordered axis.
- `st.bar_chart()`: comparisons between categories.
- `st.area_chart()`: trends with the area below the line filled.
- `st.scatter_chart()`: relationship between two numerical variables.

### External visualization libraries
- Matplotlib: create a figure and axes with `plt.subplots()`; display it with `st.pyplot(fig)`.
- Plotly Express: create interactive charts such as `px.scatter(...)`; display them with `st.plotly_chart(fig)`.

### Important distinction
A histogram groups numerical observations into bins to show a distribution. Streamlit does not have a dedicated built-in `st.histogram()` function; use Matplotlib or another plotting library for a true histogram.

## Install packages used in these lessons

Inside your activated virtual environment:

```bash
python -m pip install streamlit pandas matplotlib plotly
```

## Run a lesson

```bash
streamlit run beginner/lesson8_data_display.py
```
