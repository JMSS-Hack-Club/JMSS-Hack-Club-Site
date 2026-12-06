from __future__ import annotations

import uuid

from sqlalchemy import UUID
from sqlalchemy.orm import Mapped, mapped_column

from ..helpers.auth import generate_auth_code
from . import db


class AuthCode(db.Model):
    __tablename__ = "authcodes"
    id: Mapped[uuid.UUID] = mapped_column(UUID, primary_key=True, default=uuid.uuid4())

    code: Mapped[str] = mapped_column(nullable=False)
    valid: Mapped[bool] = mapped_column()

    def __init__(self, code:str|None=None):
        if not code:
            self.code = generate_auth_code()
            self.valid = True
        else:
            self.code = code
            self.valid = False
    def serialise(self)->dict:
        return {
            'id':self.id,
            'code':self.code,
            'valid':self.valid
        }