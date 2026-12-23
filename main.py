"""노트 관리 웹 애플리케이션."""
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from database import Base, engine
from models.note import Note
from routers.notes import router

Base.metadata.create_all(bind=engine)
app = FastAPI(title='노트 관리')
templates = Jinja2Templates(directory=str(Path(__file__).parent / 'templates'))
app.include_router(router)


@app.get('/')
def home(request: Request):
    return templates.TemplateResponse(request=request, name='home.html', context={})
