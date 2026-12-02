import secrets

from dotenv import load_dotenv
from flask import Flask

from app.helpers.paths import resource_path

from .routes import register_routes

def create_app():
    load_dotenv()

    app = Flask(
        "JMSSHC",
        template_folder=resource_path("templates"),
        static_folder=resource_path("static"),
    )

    app.secret_key = secrets.token_hex(32)
    app.config.update(
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )

    from .models import create_db
    create_db(app)
    register_routes(app)

    return app
