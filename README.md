# Task CRUD API with SQLite

A RESTful CRUD API built with **FastAPI** and **SQLite**. This project allows users to create, read, update, and delete tasks while storing all data permanently in a SQLite database.

---

## Features

- Create tasks
- View all tasks
- View a single task
- Update tasks
- Delete tasks
- Persistent SQLite database
- Automatic database and table creation
- Swagger API documentation

---

## Why SQLite?

SQLite was chosen because it is lightweight, serverless, and requires no separate database installation. It stores all data in a single file (`tasks.db`), making it ideal for small applications and learning backend development.

---

## Database

The database file is automatically created when the application starts.

```
tasks.db
```

The application automatically:

- Creates the database if it does not exist.
- Creates the `tasks` table if it does not exist.
- Inserts three example tasks only on the first run.

---

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn

---

## Installation

```bash
pip install fastapi uvicorn
```

---

## Run the project

```bash
uvicorn main:app --reload
```

Open:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | API information |
| GET | /health | Health check |
| GET | /tasks | Get all tasks |
| GET | /tasks/{id} | Get a single task |
| POST | /tasks | Create a task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

---

## Example SQL Query

```sql
SELECT * FROM tasks;
```

This query returns every task stored in the database.

---

## Database Screenshot

(Add your SQLite viewer screenshot here.)

Example:

```markdown
![Database](Images/DB.png)
```

---

## Swagger Screenshot

```markdown
![Swagger](Images/Swagger.png)
```

---

## Technologies Used

- Python
- FastAPI
- SQLite
- sqlite3
- Swagger UI