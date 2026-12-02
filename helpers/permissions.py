from enum import IntEnum, IntFlag, auto

class Perms(IntFlag):
    CREATE_NOTICE = auto()

    CLUB_MEMBER = auto()
    CLUB_LEADER = auto()
    CLUB_COLEADER = auto()

def calculate_permission_int(permissions)->int:
    return 0

def permissions()->list[str]:
    return []