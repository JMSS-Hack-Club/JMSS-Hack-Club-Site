from enum import IntEnum, IntFlag, auto


class Perms(IntFlag):

    VIEW_PRIVATE_NOTICE     = 2**0
    CREATE_NOTICE           = 2**1
    DELETE_NOTICE           = 2**2
    CREATE_PUBLIC_NOTICE    = 2**3
    DELETE_OTHERS_NOTICE    = 2**4
    VIEW_PRIVATE_SHIP       = 2**5
    UPLOAD_SHIP             = 2**6
    UPLOAD_PUBLIC_SHIP      = 2**7
    DELETE_SHIP             = 2**8
    DELETE_OTHERS_SHIP      = 2**9
    BORROW_EQUIPMENT        = 2**10
    MANAGE_MEMBERS          = 2**11
    MANAGE_CLUB_EQUIPMENT   = 2**12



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