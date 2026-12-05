from typing import Any

from flask import Blueprint, redirect, render_template, request, session, url_for

from ..helpers.auth import login_required
from ..helpers.permissions import Perms, get_user_perms



bp = Blueprint("/", __name__)

ALLOWED_PAGES = ['home','noticeboard','ships','rules','login','profile','workshop']

def _is_ajax():
    """
    Returns true if the request looks like a JS navigation request
    """
    return request.headers.get("X-Requested-With") == "XMLHttpRequest"


def _render(page_name: str, **jinja_vars: Any):
    if page_name not in ALLOWED_PAGES:
        return render_template("404.html.j2", url_string=page_name), 404
    if _is_ajax():
        return render_template([f"{page_name}.html.j2", f"{page_name}.html"], **jinja_vars), 200
    else:
        return render_template("base.html.j2", page=page_name, **jinja_vars), 200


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
            user_perms = get_user_perms(session["user"]["sub"])
            return _render("noticeboard", can_create_notice=Perms.CREATE_NOTICE in user_perms, can_create_public_notice=Perms.CREATE_PUBLIC_NOTICE in user_perms)
    return _render("noticeboard")

@bp.route("/ships")
def serve_ships():
    return _render("ships")

@bp.route("/rules")
def serve_rules():
    return _render("rules")

@bp.route("/workshop")
@login_required
def serve_workshop():
    return _render("workshop")

@bp.route("/login")
def serve_login():
    auth_code = request.args.get('code')
    if auth_code:
        return redirect(url_for("auth.verify_club_code", auth_code=auth_code))
    return _render("login")

@bp.route("/profile")
@login_required
def serve_profile():
    return _render("profile")

@bp.route("/page/<string:page>", methods=["GET"])
def page_fragment(page: str, **kwargs):
    """
    returns page fragment
    """
    if page not in ALLOWED_PAGES:
        return render_template("404.html", url_string=page), 404

    return _render(page, **kwargs)