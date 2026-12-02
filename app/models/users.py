from __future__ import annotations

from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, mapped_column

from ..helpers.permissions import Perms
from . import db


class User(db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    sub:Mapped[str] = mapped_column()
    permissions: Mapped[Perms] = mapped_column(Integer, default=0)

    def __init__(self, sub:str, permissions:Perms|None = None):
        if not permissions:
            permissions = Perms(0)
        self.permissions = permissions
        self.sub = sub

    def serialise(self)->dict:
        return {
            "id": self.id,
            "sub": self.sub,
            "permissions":self.permissions,
        }