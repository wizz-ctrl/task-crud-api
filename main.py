from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
app = FastAPI(
    title="Task API",
    description="A simple CRUD API for managing tasks.",
    version="1.0.0"
)
connection = sqlite3.connect(
    "tasks.db",
    check_same_thread=False
                             )
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL
)
""")

connection.commit()
class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None

tasks = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "done": False
    },
    {
        "id": 2,
        "title": "Build a CRUD API",
        "done": False
    },
    {
        "id": 3,
        "title": "Push project to GitHub",
        "done": False
    }
]
cursor.execute("SELECT COUNT(*) FROM tasks")

count = cursor.fetchone()[0]
if count == 0:
    cursor.executemany(
        """
        INSERT INTO tasks (title, done)
        VALUES (?, ?)
        """,
        [
            ("Learn FastAPI", False),
            ("Build CRUD API", False),
            ("Push project to GitHub", False)
        ]
    )

    connection.commit()

@app.get("/tasks", summary="Get All Tasks")
def get_tasks():
    cursor.execute("""
        SELECT id, title, done
        FROM tasks
    """)

    rows = cursor.fetchall()

    result = []

    for row in rows:
        result.append({
            "id": row[0],
            "title": row[1],
            "done": bool(row[2])
        })

    return result


@app.get("/health", summary="Health Check")
def health():
    return {
        "status": "ok"
    }

@app.get("/tasks/{task_id}", summary="Get Task by ID")
def get_task(task_id: int):

    cursor.execute("""
        SELECT id, title, done
        FROM tasks
        WHERE id = ?
    """, (task_id,))

    row = cursor.fetchone()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }
@app.post("/tasks", status_code=201, summary="Create Task")
def create_task(task_data: TaskCreate):

    if not task_data.title.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Task title is required"
        )

    cursor.execute("""
        INSERT INTO tasks (title, done)
        VALUES (?, ?)
    """, (task_data.title, False))

    connection.commit()

    new_id = cursor.lastrowid

    return {
        "id": new_id,
        "title": task_data.title,
        "done": False
    }
@app.put("/tasks/{task_id}", summary="Update Task")
def update_task(task_id: int, task_data: TaskUpdate):
    cursor.execute("""
        SELECT id, title, done
        FROM tasks
        WHERE id = ?
    """, (task_id,))

    row = cursor.fetchone()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail=f"Task {task_id} not found"
        )

    # Update the task
    if task_data.title is not None:
        cursor.execute("""
            UPDATE tasks
            SET title = ?
            WHERE id = ?
        """, (task_data.title, task_id))

    if task_data.done is not None:
        cursor.execute("""
            UPDATE tasks
            SET done = ?
            WHERE id = ?
        """, (task_data.done, task_id))

    connection.commit()

    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }
@app.delete("/tasks/{task_id}", status_code=204, summary="Delete Task")
def delete_task(task_id: int):
    cursor.execute("""
        SELECT id
        FROM tasks
        WHERE id = ?
    """, (task_id,))

    row = cursor.fetchone()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail=f"Task {task_id} not found"
        )

    cursor.execute("""
        DELETE FROM tasks
        WHERE id = ?
    """, (task_id,))

    connection.commit()

    return None