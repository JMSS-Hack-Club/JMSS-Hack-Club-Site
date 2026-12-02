from typing import Any

from flask import Blueprint, render_template, request, redirect, url_for,jsonify

from ..models import Notice

bp = Blueprint("api", __name__)

@bp.route("/notices", methods=['GET'])
def fetch_notices():
    notices = Notice.query.all()

    return jsonify({'notices':[n.serialise() for n in notices]})