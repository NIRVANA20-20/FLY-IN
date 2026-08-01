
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


AdjacencyList: TypeAlias = dict[Node, dict[str, Node]]


class Graph:
    def __init__(self, parser: Parser) -> None:
        self.parser: Parser = parser
        self.start: Node
        self.end: Node
        self.nb_drones: int
        self.adjacency_list: AdjacencyList

    def __set_attr(self) -> None:
        pass

    def __set_start(self) -> None:
        pass

    def __set_end(self) -> None:
        pass

    def __set_nb_drones(self) -> None:
        pass

    def __set_adjacency_list(self) -> None:
        pass

    def __creat_node(self) -> None:
        pass
        

        
