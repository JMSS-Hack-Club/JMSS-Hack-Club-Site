from __future__ import annotations

import uuid
from datetime import date, datetime, time

from sqlalchemy import JSON, Date, ForeignKey, Integer, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from . import db

class Notice(db.Model):
    __tablename__ = "notices"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)

    title:Mapped[str] = mapped_column(nullable=False, default="Notice")
    data:Mapped[str] = mapped_column(default="")

    date:Mapped[date] = mapped_column(Date)
