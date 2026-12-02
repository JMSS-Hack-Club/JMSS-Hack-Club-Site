from enum import IntEnum, IntFlag, auto


class Perms(IntFlag):

    VIEW_PRIVATE_NOTICE = auto()

    CREATE_NOTICE = auto()
    DELETE_NOTICE = auto()
    CREATE_PUBLIC_NOTICE = auto()
    DELETE_OTHERS_NOTICE = auto()

    VIEW_PRIVATE_SHIP = auto()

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
