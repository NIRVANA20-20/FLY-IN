from dataclasses import dataclass

from typing_extensions import override
from hub import EndHub, Hub, StartHub
from parser import Parser
from enum_type import Zonetype
from typing import TypeAlias, Self, cast


class Node:
    """Graph node representing a zone in the map.

    Stores zone attributes such as `name`, `typezone`, `max_drones`, color,
    and a set of currently present drone ids. The node computes its movement
    cost based on the zone type during initialization.
    """

    def __init__(
        self,
        *,
        name: str,
        typezone: Zonetype,
        max_drones: int | float,
        color: str,
        id: int,
    ) -> None:
        """Initialize a graph node.

        Args:
            name: Node name.
            typezone: Zone type associated with the node.
            max_drones: Maximum number of drones allowed on the node.
            color: Display color used when logging the node.
            id: Unique identifier used for comparisons and hashing.
        """
        self.name: str = name
        self.typezone: Zonetype = typezone
        self.max_drones: int | float = max_drones
        self.color: str = color
        self.cost: float
        self.drones: set[int] = set()
        self.id: int = id
        self.__get_cost_zone()

    @override
    def __eq__(self, other: object) -> bool:
        """Return True when two nodes share the same identifier."""
        return isinstance(other, Node) and self.id == other.id

    @override
    def __hash__(self) -> int:
        """Return the hash derived from the node identifier."""
        return hash(self.id)

    def __get_cost_zone(self) -> None:
        """Set the traversal cost according to the node zone type."""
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
        """Return True when the node can accept additional drones."""
        return len(self.drones) < self.max_drones

    @override
    def __str__(self) -> str:
        """Return the node name for display purposes."""
        return f"{self.name}"

    def check_drone(self, id: int) -> bool:
        """Return True if the given drone id is currently on the node."""
        return id in self.drones

    def add_drone(self, id: int) -> None:
        """Record that a drone has entered the node."""
        self.drones.add(id)

    def remove_drone(self, id: int) -> None:
        """Remove a drone id from the node when it leaves."""
        if id in self.drones:
            self.drones.remove(id)


class Edge:
    def __init__(
        self, *, zone_one: Node, zone_two: Node, max_link_capacity: int
    ) -> None:
        """Undirected edge between two `Node` objects with a capacity.

        The edge tracks drones that are currently on the link and enforces
        a `max_link_capacity` constraint.
        """
        self.zone_one: Node = zone_one
        self.zone_two: Node = zone_two
        self.drones: set[int] = set()
        self.max_link_capacity: int = max_link_capacity

    @override
    def __str__(self) -> str:
        """Return a readable representation of the connected nodes."""
        return f"[{self.zone_one}, {self.zone_two}]"

    def check_drone(self, id: int) -> bool:
        """Return True if the given drone id is currently on the edge."""
        return id in self.drones

    def check_if_is_available(self) -> bool:
        """Return True when the edge can accept additional drones."""
        return len(self.drones) < self.max_link_capacity

    def add_drone(self, id: int) -> None:
        """Record that a drone has entered the edge."""
        self.drones.add(id)

    def remove_drone(self, id: int) -> None:
        """Remove a drone id from the edge when it leaves."""
        self.drones.remove(id)


@dataclass(frozen=True)
class NodeChain:
    """Pair a neighboring node with the edge used to reach it."""

    node: Node
    edge: Edge | None

    @override
    def __str__(self) -> str:
        """Return a readable representation of the chain entry."""
        return f"{self.node}, {self.edge}"


AdjacencyList: TypeAlias = dict[Node, list[NodeChain]]


class Graph:
    """Graph representation of the parsed map and its drone capacity.

    The graph stores the start and end nodes, all intermediate nodes and
    the adjacency list used by the path-finding and simulation layers.
    """

    class Builder:
        """Helper to construct a `Graph` instance from parsed input.

        The `Builder` converts parsed hubs and connections into `Node` and
        `Edge` objects and assembles the adjacency list needed by the rest
        of the system.
        """

        def __init__(self, parser: Parser):
            """Initialize the builder from a parsed input model.

            Args:
                parser: Parsed input data containing hubs, connections and
                    drone count information.
            """
            self.parser: Parser = parser
            self.start: Node
            self.end: Node
            self.adjacency_list: AdjacencyList = AdjacencyList()
            self.nb_drones: int
            self.id_node: int = 0

        def set_start(self) -> Self:
            """Create and store the start node.

            Returns:
                The builder instance for chaining.
            """
            start_hub: StartHub = cast(StartHub, self.parser.starthub)
            self.start = self.__create_node(start_hub)
            return self

        def set_end(self) -> Self:
            """Create and store the end node.

            Returns:
                The builder instance for chaining.
            """
            end_hub: EndHub = cast(EndHub, self.parser.endhub)
            self.end = self.__create_node(end_hub)
            return self

        def set_nbdrones(self) -> Self:
            """Copy the number of drones from the parser.

            Returns:
                The builder instance for chaining.
            """
            self.nb_drones = self.parser.nbdrones
            return self

        def set_adjacencylist(self) -> Self:
            """Build the bidirectional adjacency list from connections.

            Returns:
                The builder instance for chaining.
            """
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
            """Return the node corresponding to the given hub name."""
            if self.start.name == hub_name:
                return self.start
            elif self.end.name == hub_name:
                return self.end
            else:
                for node in self.adjacency_list.keys():
                    if node.name == hub_name:
                        return node
            return self.__create_node(self.parser.hubs[hub_name])

        def __create_node(self, hub: Hub) -> Node:
            """Create a node from the provided hub definition."""
            self.id_node += 1
            return Node(
                name=hub.name,
                typezone=hub.metadata.zone,
                max_drones=hub.metadata.max_drones,
                color=hub.metadata.color,
                id=self.id_node,
            )

        def build(self) -> "Graph":
            """Construct the final graph instance.

            Returns:
                A `Graph` populated from the builder state.
            """
            graph: Graph = Graph(self)
            return graph

    def __init__(self, builder: Builder) -> None:
        """Initialize the graph container from a builder.

        Args:
            builder: Builder containing the populated graph data.
        """
        self.nb_drones: int = builder.nb_drones
        self.start: Node = builder.start
        self.end: Node = builder.end
        self.adjacency_list: AdjacencyList = builder.adjacency_list
