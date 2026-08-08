import itertools
import heapq
from typing import TypeAlias
from path import Path
from graph import Graph, Node, Edge
from enum_type import Zonetype

PathLinkType: TypeAlias = dict[Node, tuple[Node, Edge | None] | None]


class Djkstra:
    def __init__(self, graph: Graph) -> None:
        self.graph: Graph = graph

    def get_shortest_path(self, removed_node: Node | None) -> Path | None:
        counter = itertools.count()
        queue: list[tuple[float, int, Node]] = []
        nodes_visited: set[Node] = set()
        nodes_cost: dict[Node, float] = {
            node: float("inf") for node in self.graph.adjacency_list.keys()
        }
        path_link: PathLinkType = {
            node: None for node in self.graph.adjacency_list.keys()
        }

        nodes_cost[self.graph.start] = 0
        heapq.heappush(queue, (0, next(counter), self.graph.start))

        while queue:
            cost_node, _, current_node = heapq.heappop(queue)

            if (
                cost_node != nodes_cost[current_node]
                or current_node in nodes_visited
                or current_node == removed_node
                or current_node.typezone == Zonetype.BLOCKED
                or current_node.max_drones == 0
            ):
                continue

            nodes_visited.add(current_node)

            if current_node == self.graph.end:
                return self.__get_path(path_link)

            for nodes_chain in self.graph.adjacency_list[current_node]:
                if (
                    nodes_chain.node.typezone == Zonetype.BLOCKED
                    or nodes_chain.node == removed_node
                    or nodes_chain.node.max_drones == 0
                ):
                    continue

                sum_cost: float = cost_node + nodes_chain.node.cost
                if sum_cost < nodes_cost[nodes_chain.node]:
                    nodes_cost[nodes_chain.node] = sum_cost
                    path_link[nodes_chain.node] = (current_node, nodes_chain.edge)
                    heapq.heappush(queue, (sum_cost, next(counter), nodes_chain.node))

        return None

    def __get_path(self, path_link: PathLinkType) -> Path:
        path: Path = Path()
        current_node: Node | None = self.graph.end

        while current_node:
            previous = path_link[current_node]
            if previous is None:
                break
            previous_node, edge = previous
            path.add_to_path((current_node, edge))
            current_node = previous_node

        path.reverse_path()
        return path

    def find_all_shortes_paths(self) -> list[Path]:
        paths: list[Path] = []
        path: Path | None
        removed: Node

        short_path: Path | None = self.get_shortest_path(None)
        if short_path is None:
            raise ValueError("No path exists in this graph")

        paths.append(short_path)

        for i in range(1, len(short_path.path) - 1):
            removed = short_path.path[i][0]
            path = self.get_shortest_path(removed)
            if path and path not in paths:
                paths.append(path)

        paths = list(
            filter(
                lambda path: len(path.path) == len(short_path.path),
                paths,
            )
        )
        paths.sort(key=lambda x: len(x), reverse=False)
        return paths
