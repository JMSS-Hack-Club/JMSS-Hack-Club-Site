
import os
import re

from authlib.integrations.flask_client import OAuthError
from flask import Blueprint, redirect, request, session, url_for
from markupsafe import escape

from app.helpers.auth import login_required
from app.helpers.permissions import Group, Perms

from ..extensions import db, oauth
from ..helpers.server import _json_error, _json_success
from ..models import AuthCode, User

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

    if not user:
        user = User(sub=claims["sub"], permissions=Perms(session.get('user_group',Group.CLUB_MEMBER)))
        print('Created user with permissions ', user.permissions)
        db.session.add(user)
        db.session.commit()
    session.clear()

    session["user"] = {
        "sub": claims["sub"],
        "email":claims.get("email"),
        "name": claims.get("name"),
        "data":user.serialise()
        }
    return redirect(url_for("/.serve_profile"))

@bp.route("/vcc")
def verify_club_code():
    user_code = request.args.get('auth_code')
    if not user_code:
        return _json_error('Invalid Code. ACN', 403)
    user_code = user_code.upper()
    regex= re.compile('([A-Z0-9]{4}-[A-Z0-9]{3}-[A-Z0-9]{4}|[a-zA-Z0-9]{64})')
    if not regex.fullmatch(user_code):
        return _json_error('Invalid Code. RMF', 403)

    auth_code = AuthCode.query.filter(AuthCode.code==user_code)

    if user_code.lower() == os.getenv('CLUB_CODE_OVERRIDE'):
        cco_code = auth_code.first()
        if cco_code and not cco_code.valid:
            return _json_error('Invalid Code. ACI', 403)
        session['user_authorised_to_login'] = True
        session['user_group'] = Group.CLUB_LEADER
        db.session.add(
            AuthCode(code=user_code)
        )
        db.session.commit()
        return redirect(url_for("auth.login"))


    auth_code_valid = auth_code.filter(AuthCode.valid == True).first()
    if not auth_code_valid:
        return _json_error('Invalid Code. ACS', 403)

    session['user_member_code'] = user_code
    session['user_authorised_to_login'] = True
    session['user_group'] = Group.CLUB_MEMBER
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

