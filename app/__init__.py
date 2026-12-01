import os
import secrets

from authlib.integrations.flask_client import OAuth, OAuthError
from dotenv import dotenv_values, load_dotenv
from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from markupsafe import escape

from helpers.auth import login_required
from helpers.paths import resource_path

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

    register_routes(app)

    return app
