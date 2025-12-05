from enum import Enum

DEPARTMENT_TYPE_CHOICES = [(1, "Academic"), (2, "Non-Academic")]


MEMBERSHIP_TYPE_ID_CHOICES = [
    (1, "Head of Department"),
    (2, "Office Bearer"),
    (3, "Faculty"),
    (4, "Student"),
]


class MemberShipChoices(Enum):
    HEAD_OF_DEPARTMENT = "Head of Department"
    OFFICE_BEARER = "Office Bearer"
    FACULTY = "Faculty"
    STUDENT = "Student"
    ANONYMOUS = "Anonymous"
