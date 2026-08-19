from enum import Enum, auto


class Zonetype(Enum):
    """Enumeration of possible zone types used by nodes.

    Values influence movement costs and availability (e.g. `BLOCKED`).
    """
    NORMAL = auto()
    RESTRICTED = auto()
    PRIORITY = auto()
    BLOCKED = auto()


class Linetype(Enum):
    """Enumeration representing the different kinds of input lines."""
    NB_DRONES = auto()
    HUB = auto()
    START_HUB = auto()
    END_HUB = auto()
    CONNECTION = auto()
