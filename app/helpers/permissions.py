from enum import IntEnum, IntFlag, auto

from ..models import User


class Perms(IntFlag):
    CREATE_NOTICE = auto()
    DELETE_NOTICE = auto()
    CREATE_PUBLIC_NOTICE = auto()
    DELETE_OTHERS_NOTICE = auto()

    UPLOAD_SHIP = auto()
    UPLOAD_PUBLIC_SHIP = auto()
    DELETE_SHIP = auto()
    DELETE_OTHERS_SHIP = auto()

    BORROW_EQUIPMENT = auto()

    UPDATE_MEMBERS = auto()

class Group(IntEnum):
    VISITOR = 0
    CLUB_MEMBER = Perms.CREATE_NOTICE + Perms.DELETE_NOTICE + Perms.UPLOAD_SHIP + Perms.UPLOAD_PUBLIC_SHIP + Perms.DELETE_SHIP 
    CLUB_COLEADER = CLUB_MEMBER + Perms.CREATE_PUBLIC_NOTICE + Perms.DELETE_OTHERS_NOTICE + Perms.DELETE_OTHERS_SHIP
    CLUB_LEADER = CLUB_COLEADER + Perms.UPDATE_MEMBERS

def get_user_permissions(sub) -> list[str]:
    return []

def user_has_permissions(sub:str, permissions : Perms) -> bool:
    user:User = User.query.filter(User.id == sub).first_or_404()

    if not user:
        return False
    return permissions in user.permissions