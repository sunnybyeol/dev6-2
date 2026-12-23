"""노트 입력 검증과 변경 규칙을 관리한다."""
from models.note import Note
from repositories import notes as repo


def validate(title, body):
    if not title.strip() or not body.strip():
        raise ValueError('제목과 내용을 입력해 주세요.')
    if len(title.strip()) > 120:
        raise ValueError('제목은 120자 이하여야 합니다.')


def create(db, title, body):
    validate(title, body)
    return repo.save_note(db, Note(title=title.strip(), body=body.strip()))


def update(db, note, title, body):
    validate(title, body)
    note.title, note.body = title.strip(), body.strip()
    return repo.save_note(db, note)
