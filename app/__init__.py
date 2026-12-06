import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate

from app.extensions import db, oauth
from app.helpers.logging import initialise_logging
from app.helpers.paths import resource_path
from app.routes import register_routes


def create_app():
    initialise_logging()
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

    # @app.template_filter()
    # def get_user_perms(sub):
    #     from .helpers.permissions import get_user_perms
    #     return get_user_perms(sub)

    # @app.template_filter()
    # def perms():
    #     from .helpers.permissions import Perms
    #     return Perms

    # @app.template_filter()
    # def group():
    #     from .helpers.permissions import Group
    #     return Group

    @app.context_processor
    def handle_context():
        from .helpers.permissions import Group, Perms, get_user_perms


        return {"Perms": Perms, "Group": Group, "get_user_perms": get_user_perms}
    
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

    from logging import getLogger
    log= getLogger('app')
    log.info('Starting up Flask app')

    return app
