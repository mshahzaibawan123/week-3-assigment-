import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(__file__), "tasks.db")

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0
        )
    """)

    connection.commit()

    count = connection.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    if count == 0:
        example_tasks = [
            ("Buy groceries", "Buy milk and eggs", 0),
            ("Study Python", "Practice FastAPI and SQLite", 0),
            ("Complete assignment", "Finish the database assignment", 0)
        ]

        connection.executemany(
            """
            INSERT INTO tasks (title, description, completed)
            VALUES (?, ?, ?)
            """,
            example_tasks
        )

        connection.commit()

    connection.close()