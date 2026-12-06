from __future__ import annotations

from markupsafe import escape
from sqlalchemy import Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column

from . import db


class Equipment(db.Model):
    __tablename__ = "equipment"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    name: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str] = mapped_column()

    cost: Mapped[int] = mapped_column(nullable=False)

    # current_user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'))

    available: Mapped[bool] = mapped_column(Boolean, default=True)

    cover_image: Mapped[str] = mapped_column(nullable=False)

    def __init__(self, name:str, cost:int, cover_image:str, description="", available=True, **extra):
        self.name = name
        self.description = description
        self.cost = cost
        self.available = available
        self.cover_image = escape(cover_image)


    def serialise(self)->dict:
        return {
            "id": self.id,
            "name": self.name,
            "description":self.description,
            "cost":self.cost,
            "cover_image":self.cover_image,
            "available":self.available
        }