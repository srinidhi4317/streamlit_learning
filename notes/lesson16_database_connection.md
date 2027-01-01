# Lesson 16 — Database Connection with SQLite

## Learning goals

By the end of this lesson, you should be able to:

1. Explain why an application needs a database.
2. Distinguish a Python variable, a Pandas DataFrame, and a database.
3. Explain what SQLite and SQL are.
4. Create a SQLite database connection from Python.
5. Create a table and insert, retrieve, and delete records using SQL.
6. Connect Streamlit form inputs to a database.
7. Explain why parameterised SQL and commit are important.

## 1. Why do applications need databases?

A Python variable and a Pandas DataFrame normally live in memory while the program runs. A database stores records persistently, so they can be retrieved after the application is restarted.

For example, a student management application should retain a student's name and course after the user closes the browser.

| Concept | Main purpose |
|---|---|
| Python variable | Holds a value in program memory |
| Pandas DataFrame | Organises tabular data in memory |
| Database | Stores and manages persistent records |

## 2. What is SQLite?

SQLite is a lightweight relational database engine. It stores a database in a file, such as students.db, and does not require a separate database server for a basic local application.

Python includes the sqlite3 module, so no additional SQLite package is required.

## 3. What is SQL?

SQL means Structured Query Language. It is used to communicate with relational databases.

| SQL statement | Purpose |
|---|---|
| CREATE TABLE | Creates a table |
| INSERT INTO | Adds a record |
| SELECT | Retrieves records |
| UPDATE | Changes existing records |
| DELETE | Removes records |

### Create a table

    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        course TEXT
    );

- id identifies each record.
- PRIMARY KEY makes the ID the unique identifier.
- AUTOINCREMENT generates an ID for new records.
- TEXT stores text.
- INTEGER stores whole numbers.
- IF NOT EXISTS avoids an error if the table already exists.

### Insert a record

    INSERT INTO students (name, age, course)
    VALUES ('Asha', 20, 'CSE');

### Retrieve records

    SELECT * FROM students;

The asterisk means all columns.

### Update and delete

    UPDATE students
    SET course = 'AI'
    WHERE id = 1;

    DELETE FROM students
    WHERE id = 1;

Always use a suitable WHERE condition when updating or deleting selected records.

## 4. Connect Python to SQLite

    import sqlite3

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

- sqlite3.connect() opens a connection and creates the database file if needed.
- conn.cursor() creates a cursor used to execute SQL statements.
- cursor.execute() executes a SQL statement.
- conn.commit() saves changes made by INSERT, UPDATE, or DELETE.
- conn.close() closes the connection.

For simple queries, conn.execute() can execute a statement directly without creating a separate cursor.

## 5. Insert data safely with parameters

Prefer placeholders instead of joining user input into an SQL string.

    conn.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course)
    )
    conn.commit()

The question marks are placeholders. The values are supplied separately. This helps prevent SQL injection and handles values safely.

Avoid building SQL by concatenating user-provided values into the query.

## 6. Read SQL results into Pandas

    import pandas as pd

    df = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )

read_sql_query() executes the SELECT query and returns the result as a DataFrame. Streamlit can display it with st.dataframe(df).

## 7. How Streamlit connects to the database

The example app in beginner/lesson16_database_connection.py follows this flow:

1. The user enters student details in a Streamlit form.
2. The form submit event triggers the Python code.
3. Python validates the name.
4. A SQLite connection is opened.
5. A parameterised INSERT statement saves the record.
6. commit() persists the change.
7. A SELECT query retrieves saved records.
8. Pandas converts the results into a DataFrame.
9. st.dataframe() displays the records.

## 8. Why create the table with IF NOT EXISTS?

Streamlit reruns the script when users interact with widgets. The table-creation code can therefore run repeatedly. CREATE TABLE IF NOT EXISTS ensures that an existing table is not recreated and does not cause an error.

## 9. Connection management

Close connections when you have finished using them. The practical lesson uses try/finally so the connection is closed even if an error occurs.

For larger applications, connection lifecycle and caching need more careful design. We will learn those patterns later.

## 10. Session State vs database

| Session State | SQLite database |
|---|---|
| Stores data for the current Streamlit session | Stores data persistently in a database file |
| Useful for temporary UI state | Useful for records that must remain after restart |
| Not a replacement for a database | Can be shared by app sessions subject to app design and access controls |

## 11. Connection to CareerPilot-lite

CareerPilot uses SQLite together with SQLAlchemy.

- SQLite is the database engine that stores records.
- SQLAlchemy is a Python library that helps applications work with databases through Python objects and SQL expressions.
- Database models describe the structure of stored records.
- Sessions manage database interactions.

The raw sqlite3 example in this lesson builds the foundation for understanding the project's higher-level SQLAlchemy code.

## 12. Practice assignment

1. Run the student management app.
2. Add at least three students.
3. Restart the app and check whether the records remain.
4. Add an email column to the table and update the app to collect it. For an existing database, remember that changing the CREATE TABLE statement alone does not alter an already-created table; use an appropriate schema migration or an ALTER TABLE statement.
5. Write a SELECT query that retrieves only students enrolled in AI.
6. Explain the difference between execute(), commit(), and close().
7. Explain why parameterised queries are safer than concatenating user input into SQL.

## Run the lesson

    streamlit run beginner/lesson16_database_connection.py

The app creates students.db in the current working directory. This is practice data; do not commit a database containing personal or sensitive information to GitHub.
