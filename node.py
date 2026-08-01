from enum_type import Zonetype
from typing import TypeAlias
from parser import Parser


class Node:
    def __init__(self) -> None:
        self.name: str
        self.zone: Zonetype
        self.cost: float
        self.preve: Node
        self.max_drones: int
        self.color: str
        self.current_drones: list[int]
        self.__set_cost()

    def __set_cost(self) -> None:
        match self.zone:
            case Zonetype.BLOCKED:
                self.cost = 0
            case Zonetype.RESTRICTED:
                self.cost = 2
            case Zonetype.NORMAL:
                self.cost = 1
            case Zonetype.PRIORITY:
                self.cost = 1

    def __is_zone_full(self) -> bool:
        return len(self.current_drones) == self.max_drones


class Gread:
    pass
