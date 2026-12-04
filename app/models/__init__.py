from ..extensions import db
from .auth import AuthCode
from .notices import Notice
from .users import User
from .workshop import Equipment


def create_db(app):
    with app.app_context():
        db.create_all()


__all__ = [
    "AuthCode",
    "Equipment",
    "Notice",
    "User",
    "db",
]
