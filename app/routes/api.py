
from flask import Blueprint, jsonify, request,session

from ..models import Notice, User

from ..extensions import db

from ..helpers.server import _json_success, _json_error
from ..helpers.permissions import Perms, get_user_perms
from ..helpers.auth import login_required

from sqlalchemy.exc import SQLAlchemyError

bp = Blueprint("api", __name__)


@bp.route("/notices", methods=["GET"])
def fetch_notices():
    # public - non club members can view
    notices_query = Notice.query
    if "user" not in session:
            # private - club memebrs only
            notices_query = notices_query.filter(Notice.public == True)

    notices = notices_query.all()

    # notices are returned from earliest -> latest
    notices.reverse()

    return jsonify({"notices": [n.serialise() for n in notices]})

@bp.route("/notices", methods=["POST"])
def create_notice():
    data = request.get_json()
    if "user" not in session:
        return _json_error("You are not authorised to modify the database", 403)
    user_perms = get_user_perms(session["user"]["sub"])
    if not Perms.CREATE_NOTICE in user_perms:
        return _json_error("You are not authorised to create a notice", 403)
    if not Perms.CREATE_PUBLIC_NOTICE in user_perms and data.get('public', False):
        return _json_error("You are not authorised to create a public notice", 403)
    
    notice = Notice(title=data.get("title"), content=data.get("content"), owner_sub=session["user"]["sub"], public=data.get('public'))
    try:
        db.session.add(notice)
        db.session.commit()
        return _json_success(notice.serialise(), 201)
    except Exception:
        db.session.rollback()
        return _json_error("Database error while creating notice", 500)

@bp.route("/notices", methods=["DELETE"])
@login_required
def delete_notice():
    data = request.get_json()

    notice = Notice.query.filter(Notice.id == data.get('id')).first_or_404()
    if "user" not in session:
        return _json_error("You are not authorised to modify the database", 403)

    user_perms = get_user_perms(session["user"]["sub"])

    if Perms.DELETE_NOTICE in user_perms:
        if notice.user_sub == user_perms or Perms.DELETE_OTHERS_NOTICE in user_perms:
            try:
                db.session.delete(notice)
                db.session.commit()
                return _json_success(
                    {'message': f'Notice "{notice.title}" ({notice.id}) deleted successfully'}
                )
            except SQLAlchemyError:
                db.session.rollback()
                return _json_error(
                    f'Database error while trying to delete Notice:"{notice.title}', 500
                )
        else:
            return _json_error("You are not authorised to modify this notice", 403)

    return _json_success({'message':f'Successfully deleted notice {data.get('id')}'})


@bp.route("/users", methods=['POST'])
def add_user():
    data = request.get_json()
    if "user" in session:
        user = User.query.filter(User.id == session["user"]["sub"]).first()
        if not user:
            user = User(sub=session["user"]["sub"])
            db.session.add(user)
        user.permissions = data.get('perms')
        # return _json_error(f'User <{session['user']['sub']}> already exists')
        db.session.commit()
        session["user"]["perms"] = user.permissions
        return _json_success({'user':user.serialise()})
    return _json_error('You are not authorised to add a user', 403)