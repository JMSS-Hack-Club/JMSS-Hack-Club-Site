import os

from authlib.integrations.flask_client import OAuth, OAuthError
from flask import (
    Blueprint,
    redirect,
    render_template,
    session,
    url_for,
)
from markupsafe import escape

from app.helpers.auth import login_required
from app.helpers.permissions import Perms, Group

from ..models import User

bp = Blueprint("auth", __name__)

oauth = OAuth()
oauth.register(
    name="jmsshc",
    client_id=os.getenv("OIDC_CLIENT_ID"),
    client_secret=os.getenv("OIDC_CLIENT_SECRET"),
    server_metadata_url=os.getenv("OIDC_ISSUER","https://auth.hackclub.com") + "/.well-known/openid-configuration",
    client_kwargs={
        "scope":"openid profile email name verification_status slack_id"
    }
)

base_permission = Perms(0)


@bp.route("/login")
def login():
    redirect_uri = url_for("auth_callback", _external=True)
    return oauth.jmsshc.authorize_redirect(redirect_uri)

@bp.route("/callback")
def auth_callback():
    try:
        token = oauth.jmsshc.authorize_access_token()
    except OAuthError as e:
        return f"Login failed: {e.error}", 400
    claims = token["userinfo"]

    user : User|None = User.query.filter(User.id == claims["sub"]).first()
    permissions = Perms(0)
    if user:
        permissions = user.permissions
    
    session.clear()
    session["user"] = {
        "sub": claims["sub"],
        "email":claims.get("email"),
        "name": claims.get("name"),
        "perms": permissions
        }
    return redirect(url_for("test"))

@bp.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect("/")

@bp.route("/")
def main_page():
    return render_template("index.html")

@bp.route("/test")
@login_required
def test():
    return f"Hello, {escape(session['user']['name'])}!"

