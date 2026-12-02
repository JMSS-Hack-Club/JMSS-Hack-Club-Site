
from flask import Blueprint, jsonify, request

from ..models import Notice

from ..extensions import db

from ..helpers.server import _json_success, _json_error

bp = Blueprint("api", __name__)


@bp.route("/notices", methods=["GET"])
def fetch_notices():
    notices = Notice.query.all()
    notices.reverse()

    return jsonify({"notices": [n.serialise() for n in notices]})

@bp.route("/notices", methods=["POST"])
def create_notice():
    data = request.get_json()
    notice = Notice(title=data.get("title"), content=data.get("content"))
    try:
        db.session.add(notice)
        db.session.commit()
        return _json_success(notice.serialise(), 201)
    except Exception:
        db.session.rollback()
        return _json_error("Database error while creating notice", 500)
