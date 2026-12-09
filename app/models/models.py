from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Link(Base):
    __tablename__ = 'link'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    original_link: Mapped[str] = mapped_column(String(150))
    short_link: Mapped[str] = mapped_column(String(50))

link = Link()
