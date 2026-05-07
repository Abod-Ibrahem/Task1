from typing import Optional
from datetime import datetime, date

from sqlmodel import SQLModel, Field


class Note(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    text: str
    done: bool = False
    due_date: Optional[date] = None