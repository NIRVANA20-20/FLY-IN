"""Command-line entry point for running the FLY-IN simulation.

Usage: `python main.py <input-file>`
This module parses the provided input, builds the graph, computes paths
and runs the drone simulation, printing the result to stdout.
"""

from os import wait
import sys
from parser import Parser
from graph import Graph
from algo import Djkstra
from simulation import Simulation
from errors import FlyInError

if __name__ == "__main__":
    try:
        file_name: str = sys.argv[1]
        parser: Parser = Parser(file_name)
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
        simulation: Simulation = Simulation(graph, algo)
        simulation.run()
    except (FlyInError, FileNotFoundError, PermissionError, IndexError) as e:
        print(e)
