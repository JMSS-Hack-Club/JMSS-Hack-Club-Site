import logging

from ..extensions import db

db_logger = logging.getLogger("database")

from .notices import Notice
from .users import User


def create_db(app):
    with app.app_context():
        db.create_all()


__all__ = [
    "Notice",
    "User",
    "db",
]
