*This project has been created as part of the 42 curriculum by olaizi.*

# Description

FLY-IN is a small Python project that parses a textual map describing hubs
(zones), connections and the number of drones, computes shortest routes and
simulates drones moving from a start hub to an end hub under capacity and
zone constraints. The program demonstrates pathfinding, resource reservation
and a simple terminal-based visual output of drone movements.

# Instructions

Prerequisites
- Python 3.10 or newer
- Install project development dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

Running the program
1. Prepare an input file following the format shown in the `maps/` folder.
2. Run the simulation with:

```bash
python main.py path/to/input_file.txt
```

The program prints the drones' moves turn by turn and the final number of
turns required to move all drones to the end hub.

# Algorithm choices and implementation strategy

- Parser: A line-based parser reads the input file and classifies lines into
  types (`nb_drones`, `hub`, `start_hub`, `end_hub`, `connection`). Parsers
  validate syntax and metadata and build in-memory objects used to construct
  the graph.

- Graph model: The world is represented as an undirected graph of `Node`
  objects (zones) connected by `Edge` objects (links). Each node stores
  zone type, color, capacity and a computed movement cost.

- Shortest paths: A Dijkstra-like algorithm (implemented in `Djkstra`) is
  used to compute the shortest path from start to end using per-zone costs.
  To obtain multiple disjoint shortest paths the algorithm iteratively
  removes intermediate nodes from the first shortest path and searches
  again, collecting equal-length alternatives.

- Simulation rules:
  - Drones are assigned to the available shortest paths in a round-robin
    fashion.
  - Each turn, drones attempt to reserve connections and target zones when
    moving into `RESTRICTED` zones to avoid collisions.
  - Link capacities and zone capacities are enforced; blocked zones and
    nodes with zero capacity are ignored by the pathfinder.

Design rationale: The separation of parsing, graph construction, pathfinding
and simulation keeps responsibilities clear and makes the implementation
straightforward to test and extend.

# Visual representation features

- Terminal color output: When drones move the program prints drone ids and
  zone names colored via ANSI escape sequences. Colors map to hub metadata
  (e.g., `red`, `blue`, `green`) to make the output more readable.

- Turn separation: Moves occurring in the same turn are printed on the same
  line; turns are separated by newlines. The final printed integer is the
  total number of turns used by the simulation.

These choices provide a compact and informative textual visualization that
is easy to follow in the terminal without external UI dependencies.

# Example input

Example file `maps/easy/01_linear_path.txt` (excerpt):

```
nb_drones: 3
start_hub: S 0 0 [zone=normal color=green]
end_hub: E 2 0 [zone=normal color=red]
hub: A 1 0 [zone=normal color=blue]
connection: S-A
connection: A-E
```

# Expected output

A typical run prints moves per turn, for example:

```
D1-roof1 D2-corridorA
D1-roof2 D2-tunnelB
D1-goal D2-goal
```

(Here the escape sequences color the zone names; the last line `3` is the
number of turns.)

# Resources

- Dijkstra's algorithm — classic reference: https://www.datacamp.com/tutorial/dijkstra-algorithm-in-python
- Adjacency List representation of graphs: https://datagy.io/representing-graphs-in-python/
- Python's `heapq` module documentation: https://docs.python.org/3/library/heapq.html
- ANSI color codes overview: https://en.wikipedia.org/wiki/ANSI_escape_code

# AI usage
- The AI assistant was used to:
  - Explain Dijkstra's algorithm and outline why this approach was chosen
    for finding shortest routes in the project.
  - Help draft and improve the `README.md` text and examples.
  - Improve and rephrase code docstrings for clearer, more idiomatic
    English.

  The AI-assisted work focused exclusively on documentation and explanation

# Credits
- Peers who helped during the project:
  - ytoussi
