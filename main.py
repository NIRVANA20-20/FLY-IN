from sqlite3 import paramstyle
import sys
from parser import Parser
from graph import Graph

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
        for node, nodes_chain in graph.adjacency_list.items():
            print(node, end=" => ")
            for item in nodes_chain:
                print(item, end=" | ")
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
