from database import connection, cursor
from fastapi import HTTPException
from models import TaskCreate, TaskUpdate
def get_all_tasks():
    cursor.execute("""
        SELECT id, title, done
        FROM tasks
    """)

    rows = cursor.fetchall()

    tasks = []

    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "done": bool(row[2])
        })

    return tasks
def get_task_by_id(task_id: int):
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

    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }
def create_task(title: str):

    if title.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Task title is required"
        )

    cursor.execute("""
        INSERT INTO tasks (title, done)
        VALUES (?, ?)
    """, (title, False))

    connection.commit()



    new_id = cursor.lastrowid

    return {
        "id": new_id,
        "title": title,
        "done": False
    }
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