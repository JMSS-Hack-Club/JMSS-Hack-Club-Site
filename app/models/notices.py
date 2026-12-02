from __future__ import annotations

import uuid
from datetime import date, datetime, time

from sqlalchemy import JSON, Date, ForeignKey, Integer, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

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