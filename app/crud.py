from sqlmodel import Session, select

from app.models import Note, Task



def create_note(session: Session, note: Note):
    session.add(note)
    session.commit()
    session.refresh(note)
    return note


def get_notes(session: Session, text: str = None, limit: int = 10, offset: int = 0):
    statement = select(Note)

    if text:
        statement = statement.where(Note.title.contains(text))

    statement = statement.offset(offset).limit(limit)

    return session.exec(statement).all()



def get_note(session: Session, note_id: int):
    return session.get(Note, note_id)


def update_note(session: Session, db_note: Note, data: dict):
    for key, value in data.items():
        setattr(db_note, key, value)

    session.add(db_note)
    session.commit()
    session.refresh(db_note)

    return db_note


def delete_note(session: Session, note: Note):
    session.delete(note)
    session.commit()



def create_task(session: Session, task: Task):
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def get_tasks(session: Session):
    statement = select(Task)
    return session.exec(statement).all()


def get_task(session: Session, task_id: int):
    return session.get(Task, task_id)


def update_task_done(session: Session, task: Task, done: bool):
    task.done = done

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


def delete_task(session: Session, task: Task):
    session.delete(task)
    session.commit()