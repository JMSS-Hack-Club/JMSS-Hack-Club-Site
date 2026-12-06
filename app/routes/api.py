
from logging import getLogger

from flask import Blueprint, jsonify, request, session
from sqlalchemy.exc import SQLAlchemyError

from ..extensions import db
from ..helpers.auth import login_required
from ..helpers.permissions import Perms, get_user_perms
from ..helpers.server import _json_error, _json_success
from ..models import Equipment, Notice, User

bp = Blueprint("api", __name__)

log = getLogger('app')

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
@login_required
def create_notice():
    data = request.get_json()
    if "user" not in session:
        return _json_error("You are not authorised to modify the database", 403)
    user_perms = get_user_perms()
    if not Perms.CREATE_NOTICE in user_perms:
        return _json_error("You are not authorised to create a notice", 403)
    if not Perms.CREATE_PUBLIC_NOTICE in user_perms and data.get('public', False):
        return _json_error("You are not authorised to create a public notice", 403)
    
    notice = Notice(title=data.get("title"), content=data.get("content"), owner_sub=session["user"]["sub"], public=data.get('public'))
    try:
        db.session.add(notice)
        db.session.commit()
        return _json_success(notice.serialise(), 201)
    except SQLAlchemyError:
        log.exception('DB Error - Notice Create')
        db.session.rollback()
        return _json_error("Database error while creating notice", 500)

@bp.route("/notices", methods=["DELETE"])
@login_required
def delete_notice():
    data = request.get_json()

    notice = Notice.query.filter(Notice.id == data.get('id')).first_or_404()
    if "user" not in session:
        return _json_error("You are not authorised to modify the database", 403)

    user_perms = get_user_perms()

    if Perms.DELETE_NOTICE in user_perms:
        if notice.user_sub == user_perms or Perms.DELETE_OTHERS_NOTICE in user_perms:
            try:
                db.session.delete(notice)
                db.session.commit()
                return _json_success(
                    {'message': f'Notice "{notice.title}" ({notice.id}) deleted successfully'}
                )
            except SQLAlchemyError:
                log.exception('DB Error - Notice Delete')
                db.session.rollback()
                return _json_error(
                    f'Database error while trying to delete Notice:"{notice.title}', 500
                )
        else:
            return _json_error("You are not authorised to modify this notice", 403)

    return _json_success({'message':f'Successfully deleted notice {data.get('id')}'})

@bp.route("/workshop/equipment", methods=["GET"])
@login_required
def get_equipment():
    search_query = request.args.get('search_query', '').lower()
    equipment = Equipment.query.filter(
        Equipment.name.contains(search_query)
        ).order_by(Equipment.available.desc()).all()

    return _json_success({'equipment':[e.serialise() for e in equipment]})

@bp.route("/workshop/equipment", methods=["POST"])
@login_required
def create_equipment():
    data = request.get_json()
    equipment = Equipment(
        **data
    )
    try:
        db.session.add(equipment)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        log.exception('DB Error - Equipment Create')
        return _json_error('Failed to add new equipment')
    return _json_success({'equipment':equipment.serialise()})

@bp.route("/members", methods=["GET"])
@login_required
def fetch_member_list():
    if Perms.MANAGE_MEMBERS not in get_user_perms():
        return _json_error('You are not authorised')
    members = User.query.all()
    return _json_success({'members':[m.serialise() for m in members]})

# @bp.route("/scuta", methods=["POST"])
# def set_current_user_to_admin():
#     from ..models import User
#     user = User.query.first()
#     if user:
#         assert type(user) is User
#         user.permissions = Perms(Group.CLUB_LEADER)
#         db.session.commit()
#         return _json_success(user.serialise())
#     return {}