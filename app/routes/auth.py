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
    if not user and not session['user_currently_authorised']:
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
            user = User(sub=session["user"]["sub"])
            db.session.add(user)
        user.permissions = Perms(Group.CLUB_MEMBER)
        # return _json_error(f'User <{session['user']['sub']}> already exists')
        db.session.commit()
        session["user"]["perms"] = user.permissions
    else:
        return _json_error('You are not authorised to add a user', 403)
    return redirect(url_for("/.serve_home"))

@bp.route("/vcc")
def verify_club_code():
    data = request.get_json()
    user_code = data.get('code')
    if not user_code:
        return _json_error('Invalid Code', 403)

    auth_code = AuthCode.query.filter(AuthCode.code==user_code, AuthCode.valid == True).first()

    if not auth_code:
        return _json_error('Invalid Code', 403)

    session['user_member_code'] = user_code
    session['user_currently_authorised'] = True
    return redirect(url_for("auth.login"))

@bp.route("/ccc")
def create_club_code():
    

@bp.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect("/")


@bp.route("/test")
@login_required
def test():
    return f"Hello, {escape(session['user']['name'])}!"

