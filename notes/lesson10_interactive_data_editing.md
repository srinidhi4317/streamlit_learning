# Lesson 10 — Interactive Data Editing

## 1. What is interactive data editing?

Streamlit can display a table that users can edit directly. This is useful when an app needs users to correct records, add rows, or update values without building a separate form for every field.

## 2. `st.dataframe()` vs `st.data_editor()`

- `st.dataframe(data)` displays data for viewing.
- `st.data_editor(data)` displays data and allows supported cells to be edited.
- `num_rows="dynamic"` allows users to add and delete rows.

The edited result is returned by `st.data_editor()`. In this lesson, it is stored in `edited_data`.

## 3. Column configuration

Use `st.column_config` to control how a column behaves or appears:

- `TextColumn` — text values.
- `NumberColumn` — numeric values and limits.
- `SelectboxColumn` — choose from a list.
- `CheckboxColumn` — true/false values.
- `ProgressColumn` — display a numeric progress value visually.

Example:

```python
edited = st.data_editor(
    data,
    num_rows="dynamic",
    column_config={
        "Age": st.column_config.NumberColumn(
            "Age", min_value=1, max_value=100
        )
    }
)
```

The dictionary key must match the DataFrame column name.

## 4. Displaying the result

Use `st.dataframe(edited)` to show the returned edited data. Use `st.metric()` for a simple number such as the current row count.

## 5. Important point: saving data

Editing a table does not automatically save changes permanently. The example keeps the edited result in the running app. To retain data after a rerun or app restart, combine it with Session State, a file, or a database.

## 6. Where this is useful

- Admin dashboards for editing student or employee records.
- Job-tracking apps for updating application status.
- Inventory tools for changing stock quantities.
- CareerPilot-style dashboards for reviewing structured records.

## Practice

1. Add an `Email` column using `TextColumn`.
2. Add a `Status` column with options such as Applied, Interview, and Selected.
3. Show the number of records using `st.metric()`.
4. Try adding and deleting rows.

## Run

```bash
streamlit run beginner/lesson10_interactive_data_editing.py
```
