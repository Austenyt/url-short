from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.models.models import Link

links_router = APIRouter(tags=['links'])


@links_router.post('/links')
def create_short_link(url: str, session: Session) -> dict[str, str]:
    link = Link(long_link=url)
    session.add(link)
    session.commit()
    session.refresh(link)
    return {"short_url": f'http://127.0.0.1:8000/'}

@links_router.get('/links')
def get_long_link(link: str) -> str:
    return 'received'
