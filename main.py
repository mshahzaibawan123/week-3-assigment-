from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import create_database, get_connection


app = FastAPI(
    title="Task CRUD API",
    description="A simple Task Management API built with FastAPI",
    version="1.0.0"
)


# Create database and table
create_database()


# -----------------------------
# Task Model
# -----------------------------
class Task(BaseModel):
    title: str
    description: str
    completed: bool = False


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/")
def root():
    return {
        "message": "Welcome to the Task CRUD API",
        "status": "Running"
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# -----------------------------
# Get All Tasks
# -----------------------------
@app.get("/tasks")
def get_tasks():
    connection = get_connection()

    rows = connection.execute(
        "SELECT * FROM tasks"
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]


# -----------------------------
# Get Task by ID
# -----------------------------
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    connection.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return dict(row)


# -----------------------------
# Create a New Task
# -----------------------------
@app.post("/tasks", status_code=201)
def create_task(task: Task):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO tasks (title, description, completed)
        VALUES (?, ?, ?)
        """,
        (
            task.title,
            task.description,
            task.completed
        )
    )

    connection.commit()

    task_id = cursor.lastrowid

    row = connection.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    connection.close()

    return {
        "message": "Task created successfully",
        "task": dict(row)
    }


# -----------------------------
# Update Task
# -----------------------------
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    connection = get_connection()

    existing_task = connection.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    if existing_task is None:
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    connection.execute(
        """
        UPDATE tasks
        SET title = ?, description = ?, completed = ?
        WHERE id = ?
        """,
        (
            updated_task.title,
            updated_task.description,
            updated_task.completed,
            task_id
        )
    )

    connection.commit()

    row = connection.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    connection.close()

    return {
        "message": "Task updated successfully",
        "task": dict(row)
    }


# -----------------------------
# Delete Task
# -----------------------------
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    connection = get_connection()

    existing_task = connection.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    if existing_task is None:
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()

    connection.close()

    return {
        "message": "Task deleted successfully",
        "task": dict(existing_task)
    }