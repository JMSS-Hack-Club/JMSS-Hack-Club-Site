from __future__ import annotations

from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..helpers.permissions import Perms
from . import db

burrowed_equipment = db.Table('burrowed_equipment',
                    db.Column('equipment_id', db.Integer, db.ForeignKey('equipment.id')),
                    db.Column('user_id', db.Integer, db.ForeignKey('user.id'))
                    )


class User(db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    sub:Mapped[str] = mapped_column()
    permissions: Mapped[Perms] = mapped_column(Integer, default=0)

    workshop_credits: Mapped[int] = mapped_column(Integer, default=0)

    borrowed_equipment = relationship(
        "Equipment",
        cascade="all, delete-orphan",
        lazy="dynamic",
    )

    burrowed_equipment = db.relationship('Equipment', backref='current_user')

    def __init__(self, sub:str, permissions:Perms|None = None, workshop_credits=0):
        if not permissions:
            permissions = Perms(0)
        self.permissions = permissions
        self.sub = sub
        self.workshop_credits = workshop_credits

    def serialise(self)->dict:
        return {
            "id": self.id,
            "sub": self.sub,
            "permissions":self.permissions,
            "workshop_credits":self.workshop_credits,
        }