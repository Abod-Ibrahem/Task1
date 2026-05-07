from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session

from app.db import create_db_and_tables, get_session
from app.models import Note, Task
from app.schemas import (
    NoteCreate,
    NoteUpdate,
    NoteRead,
    TaskCreate,
    TaskUpdate,
    TaskRead
)
from app import crud

app = FastAPI(title="Notes + Tasks API")


@app.on_event("startup")
def on_startup():
    create_db_and_tables()



@app.post("/notes", response_model=NoteRead, status_code=status.HTTP_201_CREATED)
def create_note(
    note: NoteCreate,
    session: Session = Depends(get_session)
):
    return crud.create_note(session, note=Note(**note.model_dump()))


@app.get("/notes", response_model=list[NoteRead])
def list_notes(
    q: str = None,
    limit: int = 10,
    offset: int = 0,
    session: Session = Depends(get_session)
):
    return crud.get_notes(session, q, limit, offset)


@app.get("/notes/{note_id}", response_model=NoteRead)
def get_note(
    note_id: int,
    session: Session = Depends(get_session)
):
    note = crud.get_note(session, note_id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    return note


@app.put("/notes/{note_id}", response_model=NoteRead)
def update_note(
    note_id: int,
    note_data: NoteUpdate,
    session: Session = Depends(get_session)
):
    note = crud.get_note(session, note_id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    return crud.update_note(
        session,
        note,
        note_data.model_dump()
    )


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(
    note_id: int,
    session: Session = Depends(get_session)
):
    note = crud.get_note(session, note_id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    crud.delete_note(session, note)



@app.post("/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    session: Session = Depends(get_session)
):
    db_task = Task(**task.model_dump())
    return crud.create_task(session, db_task)


@app.get("/tasks", response_model=list[TaskRead])
def list_tasks(
    session: Session = Depends(get_session)
):
    return crud.get_tasks(session)


@app.patch("/tasks/{task_id}", response_model=TaskRead)
def update_task_done(
    task_id: int,
    task_data: TaskUpdate,
    session: Session = Depends(get_session)
):
    task = crud.get_task(session, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return crud.update_task_done(
        session,
        task,
        task_data.done
    )


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    session: Session = Depends(get_session)
):
    task = crud.get_task(session, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    crud.delete_task(session, task)