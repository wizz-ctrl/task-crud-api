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
    if not task_data.title or task_data.title.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Task title is required"
        )
    new_id = max(task["id"] for task in tasks) + 1 if tasks else 1
    new_task = {
        "id": new_id,
        "title": task_data.title,
        "done": False
    }
    tasks.append(new_task)
    return new_task
@app.put("/tasks/{task_id}", summary="Update Task")
def update_task(task_id: int, task_data: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            if task_data.title is not None:
                task["title"] = task_data.title
            if task_data.done is not None:
                task["done"] = task_data.done
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )
@app.delete("/tasks/{task_id}", status_code=204, summary="Delete Task")
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(index)
            
            return

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )