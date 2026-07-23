from enum import Enum, auto


class Zonetype(Enum):
    NORMAL = auto()
    RESTRICTED = auto()
    PRIORITY = auto()
    BLOCKED = auto()


class Linetype(Enum):
    NBR_DRONES = auto()
    HUB = auto()
    START_HUB = auto()
    END_HUB = auto()
    CONNECTION = auto()
