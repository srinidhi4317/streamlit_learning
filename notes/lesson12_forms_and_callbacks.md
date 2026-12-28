# Lesson 12 — Forms and Callbacks

## 1. What is a form?

A form groups related input widgets so the user can enter several values and submit them together. Inputs inside a form are sent to the app when the form is submitted, rather than causing the usual app update for every change.

## 2. Creating a form

```python
with st.form("student_form"):
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    submitted = st.form_submit_button("Submit")

if submitted:
    st.write(name, age)
```

- `st.form("student_form")` creates a form with a unique key.
- Input widgets collect values.
- `st.form_submit_button()` submits the form.
- The submit button returns `True` on the rerun caused by submission.

**Important:** Use `st.form_submit_button()` inside a form. A normal `st.button()` cannot be placed inside a form. Forms cannot be nested.

## 3. Normal widgets vs forms

| Normal widgets | Widgets inside a form |
|---|---|
| Widget interaction normally triggers a rerun | Changes are sent together on submit |
| Useful for immediate/live updates | Useful for registrations and multi-field data entry |

## 4. What is a callback?

A callback is a function Streamlit runs in response to a widget event.

### Button callback — `on_click`

```python
def increase():
    st.session_state.count += 1

st.button("Increase", on_click=increase)
```

Pass the function without parentheses: `on_click=increase`, not `on_click=increase()`.

### Widget callback — `on_change`

```python
def input_changed():
    st.session_state.message = "The value changed"

st.text_input("Name", key="name", on_change=input_changed)
```

The callback runs when the widget's value is committed/changed. For a text input, this generally happens when the user presses Enter or moves focus away from the field.

## 5. Passing callback arguments

```python
def greet(name):
    st.session_state.greeting = f"Hello, {name}!"

st.button("Greet", on_click=greet, args=("Srini",))
```

- `args` passes positional arguments as a tuple.
- `kwargs` passes keyword arguments as a dictionary.

## 6. Form validation

Validate submitted values before processing them.

```python
if submitted:
    if not name.strip():
        st.error("Please enter your name.")
    elif "@" not in email:
        st.error("Please enter a valid email.")
    else:
        st.success("Form submitted!")
```

This is only basic validation. Production apps should use suitable validation rules and avoid relying only on checking whether an email contains `@`.

Useful feedback functions:

- `st.error()` — error message
- `st.warning()` — warning
- `st.info()` — information
- `st.success()` — success message

## 7. Combining forms with Session State

Use Session State to keep submitted records during the current user session.

```python
if "students" not in st.session_state:
    st.session_state.students = []

with st.form("student_form"):
    name = st.text_input("Name")
    submitted = st.form_submit_button("Register")

if submitted and name.strip():
    st.session_state.students.append({"Name": name.strip()})

st.dataframe(st.session_state.students)
```

Session State is temporary session storage, not permanent database storage. The records can be lost when the session ends or is reset.

## 8. Important points

- `st.form()` groups widgets.
- `st.form_submit_button()` submits form values.
- `on_click` is commonly used with buttons.
- `on_change` is used with supported input widgets.
- Callback functions are passed without calling them.
- `args` and `kwargs` pass callback arguments.
- Validate user input before accepting it.
- Use Session State for temporary session-level data; use a database for persistent data.

## 9. Practice assignment

Build an internship application form with:

1. Candidate name, email and college.
2. Internship domain and experience level.
3. A submit button.
4. Basic validation for required fields and email.
5. Store submitted applications in Session State.
6. Display all submitted applications in a table.

## 10. Run the lesson

```bash
streamlit run beginner/lesson12_forms_and_callbacks.py
```
