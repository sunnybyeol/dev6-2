"""노트 테이블의 읽기와 쓰기를 담당한다."""
from sqlalchemy import select
from sqlalchemy.orm import Session
from models.note import Note


def list_notes(db: Session, query: str):
    statement = select(Note).order_by(Note.id.desc())
    if query:
        statement = statement.where(Note.title.contains(query, autoescape=True))
    return db.scalars(statement).all()


def get_note(db: Session, note_id: int):
    return db.get(Note, note_id)


def save_note(db: Session, note: Note):
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


def delete_note(db: Session, note: Note):
    db.delete(note)
    db.commit()
