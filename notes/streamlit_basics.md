# Streamlit Basics — Lessons 1 to 5

## 1. What is Streamlit?

Streamlit is a Python framework used to build interactive web applications. We can create an app using Python without writing the usual HTML, CSS and JavaScript for every component.

## 2. Running an app

Run this command from the folder containing the Python file:

```bash
streamlit run filename.py
```

Streamlit starts a local web server and opens the app in a browser. Stop it from the terminal with Ctrl+C.

## 3. Text and message functions

- `st.title()` — Main page title.
- `st.header()` — Section heading.
- `st.subheader()` — Smaller heading.
- `st.write()` — Displays text and many Python objects.
- `st.text()` — Displays plain text.
- `st.markdown()` — Displays Markdown formatting.
- `st.caption()` — Displays small caption text.
- `st.success()`, `st.info()`, `st.warning()`, `st.error()` — Display status messages.

## 4. Buttons

`st.button("Click me")` creates a button and returns True when it is clicked during that run.

```python
if st.button("Find Jobs"):
    st.success("Searching for jobs...")
```

Streamlit reruns the script from top to bottom after most widget interactions. A button's click result is used in that rerun.

## 5. Input widgets

- `st.text_input()` — Gets a single-line string.
- `st.number_input()` — Gets a number; can set minimum, maximum, initial value and step.
- `st.text_area()` — Gets multiline text.

The returned value can be stored in a Python variable and used in the app.

## 6. Selection widgets

- `st.selectbox()` — Choose one option from a dropdown.
- `st.radio()` — Choose one option from a visible group.
- `st.multiselect()` — Choose multiple options; returns a list.

## Practice reminder

Try changing labels and options, adding your own inputs, and displaying the values returned by widgets. Understanding the returned values is more important than memorising syntax.
