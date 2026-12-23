"""노트 화면 요청과 리다이렉트를 처리한다."""
from pathlib import Path
from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import get_db
from repositories import notes as repo
from services import notes as service

router = APIRouter(prefix='/notes')
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parents[1] / 'templates'))


def missing():
    return RedirectResponse('/notes?missing=1', status_code=303)


@router.get('')
def list_page(request: Request, q: str = '', missing: int = 0, db: Session = Depends(get_db)):
    return templates.TemplateResponse(request=request, name='list.html',
                                      context={'notes': repo.list_notes(db, q), 'q': q, 'missing': missing})


@router.get('/new')
def new_page(request: Request):
    return templates.TemplateResponse(request=request, name='form.html', context={})


@router.post('/new')
def create(request: Request, title: str = Form(''), body: str = Form(''), db: Session = Depends(get_db)):
    try:
        service.create(db, title, body)
    except ValueError as error:
        return templates.TemplateResponse(request=request, name='form.html',
            context={'title': title, 'body': body, 'error': str(error)}, status_code=400)
    return RedirectResponse('/notes', status_code=303)


@router.get('/{note_id}')
def detail(request: Request, note_id: int, db: Session = Depends(get_db)):
    note = repo.get_note(db, note_id)
    if note is None:
        return missing()
    return templates.TemplateResponse(request=request, name='detail.html', context={'note': note})


@router.get('/{note_id}/edit')
def edit(request: Request, note_id: int, db: Session = Depends(get_db)):
    note = repo.get_note(db, note_id)
    if note is None:
        return missing()
    return templates.TemplateResponse(request=request, name='form.html', context={'note': note})


@router.post('/{note_id}/edit')
def update(request: Request, note_id: int, title: str = Form(''), body: str = Form(''), db: Session = Depends(get_db)):
    note = repo.get_note(db, note_id)
    if note is None:
        return missing()
    try:
        service.update(db, note, title, body)
    except ValueError as error:
        return templates.TemplateResponse(request=request, name='form.html',
            context={'note': note, 'title': title, 'body': body, 'error': str(error)}, status_code=400)
    return RedirectResponse(f'/notes/{note_id}', status_code=303)


@router.post('/{note_id}/delete')
def delete(note_id: int, db: Session = Depends(get_db)):
    note = repo.get_note(db, note_id)
    if note is None:
        return missing()
    repo.delete_note(db, note)
    return RedirectResponse('/notes', status_code=303)
