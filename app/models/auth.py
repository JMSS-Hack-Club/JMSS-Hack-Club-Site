from __future__ import annotations

from sqlalchemy import Integer, UUID
from sqlalchemy.orm import Mapped, mapped_column

import uuid

from ..helpers.permissions import Perms
from . import db


class AuthCode(db.Model):
    __tablename__ = ""
    id: Mapped[uuid.UUID] = mapped_column(UUID, primary_key=True, default=uuid.uuid4())

    code: Mapped[str] = mapped_column(nullable=False)
    valid: Mapped[bool] = mapped_column()

    def __init__(self):

        self.code = ''