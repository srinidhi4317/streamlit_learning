"""Lesson 16: Connect a Streamlit app to SQLite.

Run:
    streamlit run beginner/lesson16_database_connection.py

The SQLite database file students.db is created in the current working
directory the first time the app runs.
"""

import sqlite3

import pandas as pd
import streamlit as st


DATABASE_NAME = "students.db"


def get_connection():
    """Create and return a connection to the SQLite database."""
    return sqlite3.connect(DATABASE_NAME)


def create_table():
    """Create the students table if it does not already exist."""
    conn = get_connection()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                course TEXT NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def add_student(name, age, course):
    """Insert one student using parameterised SQL."""
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO students (name, age, course)
            VALUES (?, ?, ?)
            """,
            (name, age, course),
        )
        conn.commit()
    finally:
        conn.close()


def get_students():
    """Read all student records into a Pandas DataFrame."""
    conn = get_connection()
    try:
        return pd.read_sql_query(
            "SELECT * FROM students ORDER BY id",
            conn,
        )
    finally:
        conn.close()


# Create the table when the app starts or reruns.
create_table()

st.title("Student Management System")
st.write("Add student details and view records saved in SQLite.")

with st.form("student_form"):
    name = st.text_input("Student name")
    age = st.number_input("Age", min_value=1, max_value=100, value=18)
    course = st.selectbox("Course", ["CSE", "AI", "IT", "ECE"])
    submitted = st.form_submit_button("Add student")

if submitted:
    if name.strip():
        add_student(name.strip(), int(age), course)
        st.success("Student added successfully!")
    else:
        st.warning("Please enter the student's name.")

st.subheader("Saved student records")
students_df = get_students()

if students_df.empty:
    st.info("No student records yet. Add the first student above.")
else:
    st.dataframe(students_df, use_container_width=True)
