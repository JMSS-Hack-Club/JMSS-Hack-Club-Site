from enum import IntEnum, IntFlag, auto


class Perms(IntFlag):

    VIEW_PRIVATE_NOTICE = 1

    CREATE_NOTICE = 2
    DELETE_NOTICE = 4
    CREATE_PUBLIC_NOTICE = 8
    DELETE_OTHERS_NOTICE = 16

    VIEW_PRIVATE_SHIP = 32

    UPLOAD_SHIP = 64
    UPLOAD_PUBLIC_SHIP = 128
    DELETE_SHIP = 256
    DELETE_OTHERS_SHIP = 512

    BORROW_EQUIPMENT = 1024

    MANAGE_MEMBERS = 2048

class Group(IntEnum):
    VISITOR = 0
    CLUB_MEMBER = VISITOR + Perms.CREATE_NOTICE + Perms.DELETE_NOTICE + Perms.UPLOAD_SHIP + Perms.UPLOAD_PUBLIC_SHIP + Perms.DELETE_SHIP + Perms.VIEW_PRIVATE_NOTICE
    CLUB_COLEADER = CLUB_MEMBER + Perms.CREATE_PUBLIC_NOTICE + Perms.DELETE_OTHERS_NOTICE + Perms.DELETE_OTHERS_SHIP
    CLUB_LEADER = CLUB_COLEADER + Perms.MANAGE_MEMBERS


def get_user_perms(sub:str)->Perms:
    from ..models import User
    user = User.query.filter(User.sub == sub).first()
    user_perms = Perms(0)
    if user:
        assert type(user) is User
        user_perms = Perms(user.permissions)
        print(user.serialise())
    return user_perms