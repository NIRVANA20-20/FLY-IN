from typing_extensions import override

from enum_type import Zonetype
from graph import Graph, Edge, Node
from path import Path
from algo import Djkstra
from logger import DroneLogger


class Drone:
    """Represents a single drone and its progression along a path.

    The `Drone` holds its current position, reserved connections and
    provides methods to reserve and execute moves according to constraints.
    """

    def __init__(self, id: int, path: Path, goal: Node) -> None:
        """Initialize a drone assigned to a path.

        Args:
            id: Drone identifier.
            path: Path assigned to the drone.
            goal: Destination node for the drone.
        """
        self.id: int = id
        self.current_posi: int = 0
        self.path: Path = path
        self.goal: Node = goal
        self.curr_zone: Node = self.path.path[0][0]
        self.curr_conn: Edge | None = None
        self.is_finished: bool = False

    def reserve_next_move(self) -> bool:
        """Attempt to reserve the needed connection and zone for the next move.

        Returns True when the reservation is successful and the drone can
        later move into the reserved zone; otherwise returns False.
        """
        next_zone: Node | None = self.get_next_zone()
        conn: Edge | None = self.get_next_connection()
        if next_zone is None or conn is None:
            return False
        if (
            conn.check_drone(self.id)
            or next_zone.check_drone(self.id)
            or not conn.check_if_is_available()
            or not next_zone.check_if_is_available()
        ):
            return False
        conn.add_drone(self.id)
        next_zone.add_drone(self.id)
        self.curr_conn = conn
        self.curr_zone.remove_drone(self.id)
        self.log_dron_conn(next_zone)
        return True

    def move(self) -> bool:
        """Execute a move for the drone if possible.

        Handles both regular and restricted zones and returns True when the
        drone successfully advances its position.
        """
        if self.is_finished:
            return False
        next_zone: Node | None = self.get_next_zone()
        conn: Edge | None = self.get_next_connection()
        if next_zone is None or conn is None:
            return False
        if self.is_next_zone_restricted():
            return self.move_towards_restricted_zone(
                conn,
                next_zone,
            )
        return self.move_towards_regular_zone(
            conn,
            next_zone,
        )

    def move_towards_regular_zone(
        self,
        conn: Edge,
        next_zone: Node,
    ) -> bool:
        """Move the drone into a regular zone when capacity allows.

        Args:
            conn: Connection used for the move.
            next_zone: Destination zone.

        Returns:
            True when the move succeeds, otherwise False.
        """
        if self.curr_conn is None:
            if conn.check_if_is_available():
                self.curr_zone.remove_drone(self.id)
                self.curr_conn = conn
                conn.add_drone(self.id)
        if self.curr_conn:
            if next_zone.check_if_is_available():
                self.curr_zone = next_zone
                self.curr_zone.add_drone(self.id)
                self.current_posi += 1
                self.is_finished = self.is_goal_zone()
                self.log_drone_zone()
                return True
        return False

    def move_towards_restricted_zone(
        self,
        conn: Edge,
        next_zone: Node,
    ) -> bool:
        """Complete a reserved move into a restricted zone.

        Args:
            conn: Reserved connection used for the move.
            next_zone: Destination zone.

        Returns:
            True when the move succeeds, otherwise False.
        """
        if self.curr_conn is not None and self.has_reserved_next_move(
            conn, next_zone
        ):  # check reserve
            self.curr_zone.remove_drone(self.id)
            self.curr_zone = next_zone
            self.current_posi += 1
            conn.remove_drone(self.id)
            self.curr_conn = None
            self.is_finished = self.is_goal_zone()
            self.log_drone_zone()
            return True
        return False

    def has_reserved_next_move(
        self,
        conn: Edge,
        next_zone: Node,
    ) -> bool:
        """Return True when both the edge and zone are reserved."""
        return conn.check_drone(self.id) and next_zone.check_drone(self.id)

    def is_next_zone_restricted(self) -> bool:
        """Return True when the next zone is restricted."""
        next_zone: Node | None = self.get_next_zone()
        if next_zone is None:
            return False
        return next_zone.typezone == Zonetype.RESTRICTED

    def get_next_zone(self) -> Node | None:
        """Return the next node in the assigned path, if any."""
        next_pos: int = self.current_posi + 1
        if next_pos >= len(self.path.path):
            return None
        return self.path.path[next_pos][0]

    def get_next_connection(self) -> Edge | None:
        """Return the next edge in the assigned path, if any."""
        if self.current_posi >= len(self.path.path):
            return None
        return self.path.path[self.current_posi][1]

    def remove_drone_from_current_conn(self) -> None:
        """Remove the drone from its current reserved connection."""
        if self.curr_conn is not None:
            self.curr_conn.remove_drone(self.id)
            self.curr_conn = None

    def is_goal_zone(self) -> bool:
        """Return True when the drone has reached its destination."""
        return self.curr_zone == self.goal

    def log_drone_zone(self) -> None:
        """Log the drone's current zone."""
        DroneLogger.show_move_zone(
            self.id,
            self.curr_zone.name,
            self.curr_zone.color,
        )

    def log_dron_conn(self, next_zone: Node) -> None:
        """Log a move from the current zone to the next zone."""
        DroneLogger.show_move_conn(
            self.id,
            self.curr_zone.name,
            next_zone.name,
            self.curr_zone.color,
            next_zone.color,
        )

    @override
    def __str__(self) -> str:
        """Return a compact textual representation of the drone."""
        return f"D{self.id}-{self.curr_zone.name}"


class Simulation:
    """Manage and execute the drone simulation over discrete turns.

    The `Simulation` arranges `Drone` instances on computed shortest paths
    and advances them each turn until all drones reach the goal. It also
    tracks reservations and prints turn output.
    """

    def __init__(
        self,
        graph: Graph,
        algo: Djkstra,
    ) -> None:
        """Initialize the simulation from a graph and path solver.

        Args:
            graph: Graph containing the map and drone count.
            algo: Path solver used to compute shortest routes.
        """
        self.graph: Graph = graph
        self.shortest_paths: list[Path] = algo.find_all_shortes_paths()
        self.drones: list[Drone] = self.set_drones()
        self.reserved_drones: list[Drone] = []
        self.moved_drones: list[Drone] = []
        self.turns: int = 1

    def run(self) -> None:
        """Advance the simulation until all drones have reached the goal.

        Runs discrete turns, handling reservations and movement rules and
        prints the number of turns once complete.
        """
        self.log_drones_start()
        while not self.all_drones_finished():
            self.moved_drones.clear()
            for drone in self.drones:
                if drone.is_finished:
                    continue
                if (
                    drone.is_next_zone_restricted()
                    and drone not in self.reserved_drones
                ):
                    if drone.reserve_next_move():
                        self.reserved_drones.append(drone)
                        continue
                if drone.move():
                    if drone in self.reserved_drones:
                        self.reserved_drones.remove(drone)
                    self.moved_drones.append(drone)
            for drone in self.moved_drones:
                if drone not in self.reserved_drones:
                    drone.remove_drone_from_current_conn()
            print(self.turns)
            self.turns += 1
        print(self.turns - 1)

    def all_drones_finished(self) -> bool:
        """Return True when every drone has reached its destination."""
        for drone in self.drones:
            if not drone.is_finished:
                return False
        return True

    def set_drones(self) -> list[Drone]:
        """Create and assign `Drone` instances to initial zones.

        Drones are distributed across the available shortest paths in a
        round-robin fashion. Returns the list of created drones.
        """
        drones: list[Drone] = []
        if not self.shortest_paths:
            return drones
        num_paths: int = len(self.shortest_paths)
        for drone_id in range(self.graph.nb_drones):
            path_index: int = drone_id % num_paths
            drone: Drone = Drone(
                drone_id + 1,
                self.shortest_paths[path_index],
                self.graph.end,
            )
            drone.curr_zone.add_drone(drone.id)
            drones.append(drone)
        return drones

    def log_drones_start(self) -> None:
        """Log the initial positions of all drones to the console."""
        for drone in self.drones:
            drone.log_drone_zone()
        print()
