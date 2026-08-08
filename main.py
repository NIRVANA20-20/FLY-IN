import sys
from parser import Parser
from graph import Graph
from algo import Djkstra
from path import Path

if __name__ == "__main__":
    file_name: str = sys.argv[1]
    parser: Parser = Parser(file_name)
    try:
        parser.read_and_parse()
        graph: Graph = (
            Graph.Builder(parser)
            .set_start()
            .set_end()
            .set_nbdrones()
            .set_adjacencylist()
            .build()
        )
        algo: Djkstra = Djkstra(graph)
        path: Path | None = algo.get_shortest_path(None)
        path.print_path()

    except ValueError as e:
        print(e)

    # print("nb of drones is : ", parser.nbdrones)
    # print("info for start hub: ", parser.starthub)
    #
    # for name, hub in parser.dict_hub.items():
    #     print(name, hub)
    #
    # for name, connection in parser.connection.items():
    #     print(name, connection)
