from graph import Graph, Node
from enum_type import Zonetype
import heapq

from main import nodes_chain


class Djkstra:

    def __init__(self, graph: Graph) -> None:
        self.graph: Graph = graph

    def get_shortest_path(self, remved_node: Node | None) -> None:

        queue: list[tuple[float, Node]] = list()
        nodes_visited: list[Node] = list()
        nodes_cost: dict[Node, float] = {
            node: float("inf") for node in self.graph.adjacency_list.keys()
        }
        nodes_cost[self.graph.start] = 0

        heapq.heappush(queue, (0, self.graph.start))

        while queue:
            cost_node, current_node = heapq.heappop(queue)
            if (
                current_node in nodes_visited
                or current_node == remved_node
                or current_node.typezone == Zonetype.BLOCKED
                or current_node.max_drones == 0
            ):
                continue
            nodes_visited.append(current_node)
            if current_node == self.graph.end:
                pass
            for nodes_chain in self.graph.adjacency_list[current_node]:
                if (
                    nodes_chain.node.typezone == Zonetype.BLOCKED
                    or nodes_chain.node == remved_node
                    or nodes_chain.node.max_drones == 0
                ):
                    continue
                sum_cost: float = cost_node + nodes_chain.node.cost
                if sum_cost < nodes_cost[nodes_chain.node]:
                    nodes_cost[nodes_chain.node] = sum_cost
                    heapq.heappush(queue, (sum_cost, nodes_chain.node))
        return None
