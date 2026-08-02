# Task CRUD API

A simple REST API built with FastAPI that performs CRUD (Create, Read, Update, Delete) operations on an in-memory task list.

## Features

- Create tasks
- View all tasks
- View a single task
- Update tasks
- Delete tasks
- Swagger UI documentation

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn

## Installation

```bash
pip install fastapi uvicorn
```

## Run the API

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://localhost:8000
```

Swagger UI:

```
http://localhost:8000/docs
```

## Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | API information |
| GET | /health | Health check |
| GET | /tasks | List all tasks |
| GET | /tasks/{id} | Get a task |
| POST | /tasks | Create a task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

## Example curl

```bash
curl -i http://localhost:8000/tasks
```

## Swagger UI


![Swagger UI](Images/Swagger.png)