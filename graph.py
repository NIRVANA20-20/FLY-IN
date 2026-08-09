from dataclasses import dataclass
from hup_object import EndHub, Hub, StartHub
from parser import Parser
from enum_type import Zonetype
from typing import TypeAlias, Self, cast, override


class Node:

    def __init__(
        self, *, name: str, typezone: Zonetype, max_drones: int, color: str, id: int
    ) -> None:
        self.name: str = name
        self.typezone: Zonetype = typezone
        self.max_drones: int = max_drones
        self.color: str = color
        self.cost: float
        self.drones: set[int] = set()
        self.id: int = id
        self.__get_cost_zone()

    @override
    def __eq__(self, other: object) -> bool:
        return isinstance(other, Node) and self.id == other.id

    @override
    def __hash__(self) -> int:
        return hash(self.id)

    def __get_cost_zone(self) -> None:
        match self.typezone:
            case Zonetype.NORMAL:
                self.cost = 1
            case Zonetype.RESTRICTED:
                self.cost = 2
            case Zonetype.PRIORITY:
                self.cost = 1
            case Zonetype.BLOCKED:
                self.cost = float("inf")

    def check_if_is_available(self) -> bool:
        return len(self.drones) < self.max_drones

    @override
    def __str__(self) -> str:
        return f"{self.name}"

    def check_drone(self, id: int) -> bool:
        return id in self.drones

    def add_drone(self, id: int) -> None:
        self.drones.add(id)

    def remove_drone(self, id: int) -> None:
        if id in self.drones:
            self.drones.remove(id)


class Node:

    def __init__(
        self, *, name: str, typezone: Zonetype, max_drones: int, color: str, id: int
    ) -> None:
        self.name: str = name
        self.typezone: Zonetype = typezone
        self.max_drones: int = max_drones
        self.color: str = color
        self.cost: float
        self.drones: set[int] = set()
        self.id: int = id
        self.__get_cost_zone()

    @override
    def __eq__(self, other: object) -> bool:
        return isinstance(other, Node) and self.id == other.id

    @override
    def __hash__(self) -> int:
        return hash(self.id)

    def __get_cost_zone(self) -> None:
        match self.typezone:
            case Zonetype.NORMAL:
                self.cost = 1
            case Zonetype.RESTRICTED:
                self.cost = 2
            case Zonetype.PRIORITY:
                self.cost = 1
            case Zonetype.BLOCKED:
                self.cost = float("inf")

    def check_if_is_available(self) -> bool:
        return len(self.drones) < self.max_drones

    @override
    def __str__(self) -> str:
        return f"{self.name}"

    def check_drone(self, id: int) -> bool:
        return id in self.drones

    def add_drone(self, id: int) -> None:
        self.drones.add(id)

    def remove_drone(self, id: int) -> None:
        if id in self.drones:
            self.drones.remove(id)


class Edge:
    def __init__(
        self, *, zone_one: Node, zone_two: Node, max_link_capacity: int
    ) -> None:
        self.zone_one: Node = zone_one
        self.zone_two: Node = zone_two
        self.drones: set[int] = set()
        self.max_link_capacity: int = max_link_capacity

    @override
    def __str__(self) -> str:
        return f"[{self.zone_one}, {self.zone_two}]"

    def check_drone(self, id: int) -> bool:
        return id in self.drones

    def check_if_is_available(self) -> bool:
        return len(self.drones) < self.max_link_capacity

    def add_drone(self, id: int) -> None:
        self.drones.add(id)

    def remove_drone(self, id: int) -> None:
        self.drones.remove(id)


@dataclass(frozen=True)
class NodeChain:
    node: Node
    edge: Edge | None

    @override
    def __str__(self) -> str:
        return f"{self.node}, {self.edge}"


AdjacencyList: TypeAlias = dict[Node, list[NodeChain]]


class Graph:
    class Builder:
        def __init__(self, parser: Parser):
            self.parser: Parser = parser
            self.start: Node
            self.end: Node
            self.adjacency_list: AdjacencyList = AdjacencyList()
            self.nb_drones: int
            self.id_node: int = 0

        def set_start(self) -> Self:
            start_hub: StartHub = cast(StartHub, self.parser.starthub)
            self.start = self.__create_node(start_hub)
            return self

        def set_end(self) -> Self:
            end_hub: EndHub = cast(EndHub, self.parser.endhub)
            self.end = self.__create_node(end_hub)
            return self

        def set_nbdrones(self) -> Self:
            self.nb_drones = self.parser.nbdrones
            return self

        def set_adjacencylist(self) -> Self:
            zone_one: Node
            zone_two: Node
            edge: Edge
            for connection in self.parser.connection.values():
                zone_one = self.__get_node(connection.source_name)
                zone_two = self.__get_node(connection.destination_name)
                edge = Edge(
                    zone_one=zone_one,
                    zone_two=zone_two,
                    max_link_capacity=connection.max_link_capacity,
                )
                self.adjacency_list.setdefault(zone_one, []).append(
                    NodeChain(zone_two, edge)
                )
                self.adjacency_list.setdefault(zone_two, []).append(
                    NodeChain(zone_one, edge)
                )
            return self

        def __get_node(self, hub_name: str) -> Node:
            if self.start.name == hub_name:
                return self.start
            elif self.end.name == hub_name:
                return self.end
            else:
                for node in self.adjacency_list.keys():
                    if node.name == hub_name:
                        return node
            return self.__create_node(self.parser.dict_hub[hub_name])

        def __create_node(self, hub: Hub) -> Node:
            self.id_node += 1
            return Node(
                name=hub.name,
                typezone=hub.metadata.zone,
                max_drones=hub.metadata.max_drones,
                color=hub.metadata.color,
                id=self.id_node,
            )

        def build(self) -> "Graph":
            graph: Graph = Graph(self)
            return graph

    def __init__(self, builder: Builder) -> None:
        self.nb_drones: int = builder.nb_drones
        self.start: Node = builder.start
        self.end: Node = builder.end
        self.adjacency_list: AdjacencyList = builder.adjacency_list
