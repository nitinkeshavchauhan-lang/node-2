from enum import Enum


class MenuType(Enum):
    INTERNAL = "INTERNAL"
    EXTERNAL = "EXTERNAL"

    @classmethod
    def choices(cls):
        return [(key.value, key.name) for key in cls]
