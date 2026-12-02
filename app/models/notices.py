from __future__ import annotations

from datetime import date

from sqlalchemy import Date, Integer
from sqlalchemy.orm import Mapped, mapped_column

from . import db


class Notice(db.Model):
    __tablename__ = "notices"
    id: Mapped[Integer] = mapped_column(Integer, primary_key=True, autoincrement=True)

    title:Mapped[str] = mapped_column(nullable=False, default="Notice")
    content:Mapped[str] = mapped_column(default="")

    date:Mapped[date] = mapped_column(Date)

    def serialise(self)->dict:
        return {
            "id": self.id,
            "title":self.title,
            "content":self.content,
            "date":self.date
        }