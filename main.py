from fastapi import FastAPI, HTTPException
from models import TaskCreate, TaskUpdate
from database import connection, cursor
from repository import get_all_tasks, get_task_by_id, create_task, update_task, delete_task
import sqlite3



app = FastAPI(
    title="Task API",
    description="A simple CRUD API for managing tasks.",
    version="1.0.0"
)

@app.get("/tasks", summary="Get All Tasks")
def get_tasks():
    return get_all_tasks() # function defined in repository.py


@app.get("/health", summary="Health Check")
def health():
    return {
        "status": "ok"
    }

@app.get("/tasks/{task_id}", summary="Get Task by ID")
def get_task(task_id: int):
    return get_task_by_id(task_id) # function defined in repository.py

@app.post("/tasks", status_code=201, summary="Create Task")
def create_new_task(task_data: TaskCreate):
    return create_task(task_data.title) # function defined in repository.py

@app.put("/tasks/{task_id}", summary="Update Task")
def update_a_task(task_id: int, task_data: TaskUpdate):
    return update_task(task_id, task_data) # function defined in repository.py
@app.delete("/tasks/{task_id}", status_code=204, summary="Delete Task")
def delete_a_task(task_id: int):
    delete_task(task_id) # function defined in repository.py
    return None
