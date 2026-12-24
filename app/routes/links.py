from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session

from sqlalchemy import select
from fastapi.responses import RedirectResponse

from app.models.models import Link
from app.db.database import get_session
from app.config import settings
import string
import random

links_router = APIRouter(tags=['links'])


@links_router.post('/links')
def create_short_link(url: str = Body(embed=True), session: Session = Depends(get_session)) -> dict[str, str]:
    if not url.startswith("http://") and not url.startswith("https://"):
        raise HTTPException(status_code=422, detail="Invalid URL")
    vault = string.digits + string.ascii_lowercase
    code = ''.join(random.choices(vault, k=10))
    link = Link(long_link=url, code=code)
    session.add(link)
    session.commit()
    session.refresh(link)
    return {"short_url": f'{settings.host}:{settings.port}/{code}'}

@links_router.get('/{code}')
def get_code(code: str, session: Session = Depends(get_session)):
    long_link = session.scalar(select(Link).where(Link.code == code))
    if long_link is None:
        raise HTTPException(status_code=404, detail="Link not found")
    return RedirectResponse(long_link.long_link)
