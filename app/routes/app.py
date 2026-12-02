from typing import Any

from flask import Blueprint, redirect, render_template, request, session, url_for

from ..helpers.permissions import Perms

from ..models import User

bp = Blueprint("/", __name__)

ALLOWED_PAGES = ['home','noticeboard','ships','rules']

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


@bp.route("/")
def redirect_to_timetable():
    return redirect(url_for('/.serve_home'))

@bp.route("/home")
def serve_home():
    return _render("home")

@bp.route("/noticeboard")
def serve_noticeboard():
    print(session)
    if "user" in session:
        user = User.query.filter(User.sub == session['user']['sub']).first()
        if user:
            assert type(user) is User
            user_perms = Perms(user.permissions)
            print(user_perms)
            return _render("noticeboard", can_create_notice=Perms.CREATE_NOTICE in user_perms, can_create_public_notice=Perms.CREATE_PUBLIC_NOTICE in user_perms)
    return _render("noticeboard")

@bp.route("/ships")
def serve_ships():
    return _render("ships")

@bp.route("/route")
def server_rules():
    return _render("rules")

@bp.route("/page/<string:page>", methods=["GET"])
def page_fragment(page: str, **kwargs):
    """
    returns page fragment
    """
    if page not in ALLOWED_PAGES:
        return render_template("404.html", url_string=page), 404

    return _render(page, **kwargs)