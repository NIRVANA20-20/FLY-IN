from enum import Enum, auto


class Zonetype(Enum):
    NORMAL = auto()
    RESTRICTED = auto()
    PRIORITY = auto()
    BLOCKED = auto()


class Linetype(Enum):
    NB_DRONES = auto()
    HUB = auto()
    START_HUB = auto()
    END_HUB = auto()
    CONNECTION = auto()
