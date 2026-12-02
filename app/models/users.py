from __future__ import annotations

from datetime import date

from sqlalchemy import Date, Integer
from sqlalchemy.orm import Mapped, mapped_column

from ...helpers.permissions import Perms

from . import db


class User(db.Model):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(primary_key=True, unique=True)

    permissions: Mapped[Perms] = mapped_column(Integer, default=0)

    def serialise(self)->dict:
        return {
            "id": self.id,
            "permissions":self.permissions,
        }