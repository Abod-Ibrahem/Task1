from typing import Optional
from datetime import datetime, date
from sqlmodel import SQLModel



class NoteCreate(SQLModel):
    title: str
    content: str


class NoteUpdate(SQLModel):
    title: str
    content: str


class NoteRead(SQLModel):
    id: int
    title: str
    content: str
    created_at: datetime


class TaskCreate(SQLModel):
    text: str
    due_date: Optional[date] = None


class TaskUpdate(SQLModel):
    done: bool


class TaskRead(SQLModel):
    id: int
    text: str
    done: bool
    due_date: Optional[date]