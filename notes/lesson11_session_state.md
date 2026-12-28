# Lesson 11 — Session State and Dynamic Updates

## 1. Why do we need Session State?

Streamlit reruns a script from top to bottom when a user interacts with a widget. A normal Python variable is recreated during that rerun, so it may not preserve the value we expected.

`st.session_state` stores values across reruns for the current user's session.

## 2. Initialize a value

Check whether a key exists before setting its initial value:

```python
if "count" not in st.session_state:
    st.session_state.count = 0
```

This prevents the value from being reset to zero on every rerun.

## 3. Read and update values

You can use attribute or dictionary syntax:

```python
st.session_state.count += 1
# Equivalent access:
st.session_state["count"]
```

## 4. Callbacks

A callback is a function Streamlit runs when a widget interaction triggers it. For example:

```python
def increase():
    st.session_state.count += 1

st.button("Increase", on_click=increase)
```

The callback updates the stored value, and Streamlit reruns the script to display the new value.

## 5. Widget keys

A widget's `key` gives it an identifier and makes its value available in Session State:

```python
st.text_input("Your name", key="name")
st.write(st.session_state.name)
```

Avoid assigning to a widget's Session State key after that widget has already been created in the same run. Use a callback or initialize the value before creating the widget.

## 6. Session State vs permanent storage

- Session State: temporary state for a user's active session.
- File or database: storage intended to persist beyond the current session.

Do not treat Session State as a replacement for a database.

## 7. Where it is useful

- Shopping cart quantities.
- Multi-step forms.
- Dashboard filters and counters.
- Tracking selected jobs or application status in a CareerPilot-style app.

## Practice

1. Add a button that increases a score by 5.
2. Add a reset button.
3. Add a text input with a key and display its value.
4. Create a list in Session State and append an item when a button is clicked.

## Run

```bash
streamlit run beginner/lesson11_session_state.py
```
