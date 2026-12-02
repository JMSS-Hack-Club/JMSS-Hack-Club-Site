import secrets

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate

from app.helpers.paths import resource_path

from .routes import register_routes
from .extensions import db, oauth

from pathlib import Path

import os

def create_app():
    load_dotenv()

    app = Flask(
        "JMSSHC",
        template_folder=resource_path("templates"),
        static_folder=resource_path("static"),
    )

    db_file = Path("./data/database.sqlite")

    app.config.update(
        SECRET_KEY=os.getenv('SECRET_KEY'),
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    app.config.setdefault(
        "SQLALCHEMY_DATABASE_URI",f"sqlite:///{db_file.resolve().as_posix()}"
    )

    
    db.init_app(app)
    Migrate(app,db)

    oauth.init_app(app)
    oauth.register(
        name="jmsshc",
        client_id=os.getenv("OIDC_CLIENT_ID"),
        client_secret=os.getenv("OIDC_CLIENT_SECRET"),
        server_metadata_url=os.getenv("OIDC_ISSUER","https://auth.hackclub.com") + "/.well-known/openid-configuration",
        client_kwargs={
            "scope":"openid profile email name verification_status slack_id"
        }
    )

    from .models import create_db
    create_db(app)
    register_routes(app)



    return app
