from ..extensions import db

from .notices import Notice
from .users import User
from .auth import AuthCode


def create_db(app):
    with app.app_context():
        db.create_all()


__all__ = [
    "AuthCode",
    "Notice",
    "User",
    "db",
]
