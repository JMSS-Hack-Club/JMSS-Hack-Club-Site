import os

from authlib.integrations.flask_client import OAuth, OAuthError
from flask import (
    Blueprint,
    redirect,
    render_template,
    session,
    url_for,
    request
)
from markupsafe import escape

from app.helpers.auth import login_required
from app.helpers.permissions import Group, Perms

from ..extensions import oauth, db

from ..models import User, AuthCode

from ..helpers.server import _json_error, _json_success

bp = Blueprint("auth", __name__)



base_permission = Perms(0)


@bp.route("/login")
def login():
    if not session.get('user_authorised_to_login', False):
        return _json_error("User not authorised", 403)
    redirect_uri = url_for("auth.callback", _external=True)
    return oauth.jmsshc.authorize_redirect(redirect_uri)

@bp.route("/callback")
def callback():
    try:
        token = oauth.jmsshc.authorize_access_token()
    except OAuthError as e:
        return _json_error(f"Login failed: {e.error}", 400)
    claims = token["userinfo"]

    user : User|None = User.query.filter(User.id == claims["sub"]).first()
    if not user and not session.get('user_authorised_to_login', False):
            return _json_error("Not allowed.", 403)
    session.clear()
    session["user"] = {
        "sub": claims["sub"],
        "email":claims.get("email"),
        "name": claims.get("name"),
        }

    if "user" in session:
        user = User.query.filter(User.id == session["user"]["sub"]).first()
        if not user:
            user = User(sub=session["user"]["sub"], permissions=Perms(Group.CLUB_MEMBER))
            db.session.add(user)
            db.session.commit()
    return redirect(url_for("/.serve_home"))

@bp.route("/vcc")
def verify_club_code():
    user_code = request.args.get('auth_code')
    if not user_code:
        return _json_error('Invalid Code', 403)

    auth_code = AuthCode.query.filter(AuthCode.code==user_code, AuthCode.valid == True).first()

    if not auth_code:
        return _json_error('Invalid Code', 403)

    session['user_member_code'] = user_code
    session['user_authorised_to_login'] = True
    return redirect(url_for("auth.login"))

@bp.route("/ccc", methods=['POST'])
def create_club_code():
    auth_code = AuthCode()

    db.session.add(auth_code)
    db.session.commit()

    return _json_success({'auth_code':auth_code.serialise()})

@bp.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect("/")


@bp.route("/test")
@login_required
def test():
    return f"Hello, {escape(session['user']['name'])}!"

