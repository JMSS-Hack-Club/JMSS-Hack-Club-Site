import functools
import os
import secrets

from authlib.integrations.flask_client import OAuth, OAuthError
from dotenv import dotenv_values, load_dotenv
from flask import Flask, jsonify, redirect, render_template, session, url_for, request
from flask_sqlalchemy import SQLAlchemy
from markupsafe import escape

from helpers.paths import resource_path


def create_app():
    load_dotenv()

    app = Flask(
        "JMSSHC",
        template_folder=resource_path("templates"),
        static_folder=resource_path("static")
    )

    app.secret_key = secrets.token_hex(32)
    app.config.update(SESSION_COOKIE_SECURE=True, SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

    oauth = OAuth(app)
    oauth.register(
        name="jmsshc",
        client_id=os.getenv("OIDC_CLIENT_ID"),
        client_secret=os.getenv("OIDC_CLIENT_SECRET"),
        server_metadata_url=os.getenv("OIDC_ISSUER","https://auth.hackclub.com") + "/.well-known/openid-configuration",
        client_kwargs={
            "scope":"openid profile email name verification_status slack_id"
        }
    )

    # db = SQLAlchemy(app)

    @app.route("/login")
    def login():
        redirect_uri = url_for("auth_callback", _external=True)
        return oauth.jmsshc.authorize_redirect(redirect_uri)

    @app.route("/auth/callback")
    def auth_callback():
        try:
            token = oauth.jmsshc.authorize_access_token()
        except OAuthError as e:
            return f"Login failed: {e.error}", 400
        claims = token["userinfo"]
        session.clear()
        session["user"] = {
            "sub": claims["sub"],
            "email":claims.get("email"),
            "name": claims.get("name")
            }
        return redirect(url_for("test"))

    def login_required(view):
        @functools.wraps(view)
        def wrapped(*args, **kwargs):
            if "user" not in session:
                return redirect(url_for("login"))
            return view(*args, **kwargs)
        return wrapped

    @app.route("/logout")
    @login_required
    def logout():
        session.clear()
        return redirect("/")

    @app.route("/")
    def main_page():
        return render_template("index.html")

    @app.route("/test")
    @login_required
    def test():
        return f"Hello, {escape(session['user']['name'])}!"

    ALLOWED_PAGES = ['welcome','noticeboard','ships','rules']

    def _is_ajax():
        """
        Returns true if the request looks like a JS navigation request
        """
        return request.headers.get("X-Requested-With") == "XMLHttpRequest"


    def _render(page_name: str, **jinja_vars: Any):

        if _is_ajax():
            template = f"{page_name}.html"
            return render_template(template, **jinja_vars), 200
        else:
            return render_template("base.html", page=page_name, **jinja_vars), 200


    @app.route("/page/<string:page>", methods=["GET"])
    def page_fragment(page: str, **kwargs):
        """
        returns page fragment
        """
        if page not in ALLOWED_PAGES:
            if len(page) >= 10:
                page = page[:6] + "..."
            return render_template("404.html", url_string=page), 404

        return _render(page, **kwargs)


    return app