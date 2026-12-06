from __future__ import annotations

from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, mapped_column

from ..helpers.permissions import Perms
from . import db


class User(db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    sub:Mapped[str] = mapped_column()
    slack_id:Mapped[str] = mapped_column(default='')
    permissions: Mapped[Perms] = mapped_column(Integer, default=0)

    workshop_credits: Mapped[int] = mapped_column(Integer, default=0)

    name: Mapped[str] = mapped_column(nullable=False)

    # borrowed_equipment = relationship('Equipment', backref='current_user')

    def __init__(self, sub:str, name:str,permissions:Perms|None = None, workshop_credits=5, slack_id:str=""):
        if not permissions:
            permissions = Perms(0)
        self.permissions = permissions
        self.sub = sub
        self.name = name
        self.workshop_credits = workshop_credits
        self.slack_id = slack_id

    def serialise(self)->dict:
        return {
            "id": self.id,
            "sub": self.sub,
            "name":self.name,
            "permissions":Perms(self.permissions),
            "workshop_credits":self.workshop_credits,
            # "burrowed_equipment":self.borrowed_equipment,
            # "burrowed_equipment_count":len(self.borrowed_equipment)
        }