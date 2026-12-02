from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import Date, Integer
from sqlalchemy.orm import Mapped, mapped_column

from . import db


class Notice(db.Model):
    __tablename__ = "notices"
    id: Mapped[Integer] = mapped_column(Integer, primary_key=True, autoincrement=True)

    title:Mapped[str] = mapped_column(nullable=False, default="Notice")
    content:Mapped[str] = mapped_column(default="")

    owner_sub:Mapped[str] = mapped_column(nullable=False)

    date:Mapped[date] = mapped_column(Date)

    public:Mapped[bool] = mapped_column(default=False)

    def __init__(self,
                 owner_sub:str,
                 title='Untitled Notice',
                 content:str='',
                 public:bool=False
                 ) -> None:
        self.title = title
        self.content = content
        self.date = datetime.now().date()
        self.public = public
        self.owner_sub = owner_sub

    def serialise(self)->dict:
        return {
            "id": self.id,
            "title":self.title,
            "content":self.content,
            "scope": self.public,
            "date":self.date.isoformat()
        }