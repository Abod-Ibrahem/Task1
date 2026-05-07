# FastAPI Notes + Tasks API

A simple REST API built with FastAPI and SQLModel that manages notes and tasks using SQLite.

---

## Features

### Notes
- Create a note
- List notes (with search + pagination)
- Get a single note
- Update a note
- Delete a note

### Tasks
- Create a task
- List tasks
- Update task status (done / not done)
- Delete a task

---

## Tech Stack

- FastAPI
- SQLModel
- SQLite
- Pytest (for testing)
- Uvicorn (ASGI server)

---

## Project Structure

```text
app/
│
├── main.py        # FastAPI entry point
├── db.py          # Database setup
├── models.py      # Database models
├── schemas.py     # Pydantic schemas
├── crud.py        # Database operations
│
tests/
└── test_notes.py  # Basic tests