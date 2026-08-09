from enum_type import Zonetype
from graph import Graph, Edge, Node
from path import Path
from algo import Djkstra
from log import DroneLogger


class Drone:
    def __init__(self, id: int, path: Path, goal: Node) -> None:
        self.id: int = id
        self.current_posi: int = 0
        self.path: Path = path
        self.goal: Node = goal

        self.curr_zone: Node = self.path.path[0][0]
        self.curr_conn: Edge | None = None
        self.is_finished: bool = False

    def reserve_next_move(self) -> bool:
        """
        Reserve the connection and the next zone for a move
        towards a restricted zone.

        Reservation does not move the drone.
        """
        next_zone: Node | None = self.get_next_zone()
        conn: Edge | None = self.get_next_connection()

        if next_zone is None or conn is None:
            return False

        # The connection or zone is already occupied/reserved.
        if (
            conn.check_drone(self.id)
            or next_zone.check_drone(self.id)
            or not conn.check_if_is_available()
            or not next_zone.check_if_is_available()
        ):
            return False

        conn.add_drone(self.id)
        next_zone.add_drone(self.id)

        return True

    def move(self) -> bool:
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
        """
        Move to a normal/regular zone.

        The drone needs the connection and the destination zone
        to be available.
        """

        # If we don't already occupy the connection, acquire it.
        if self.curr_conn is None:
            if not conn.check_if_is_available():
                return False

            conn.add_drone(self.id)
            self.curr_conn = conn

        # Make sure the connection belongs to this drone.
        if not self.curr_conn.check_drone(self.id):
            return False

        # The destination must be available.
        if not next_zone.check_if_is_available() and not next_zone.check_drone(self.id):
            return False

        # Leave current zone.
        self.curr_zone.remove_drone(self.id)

        # Enter next zone.
        self.curr_zone = next_zone

        if not self.curr_zone.check_drone(self.id):
            self.curr_zone.add_drone(self.id)

        self.current_posi += 1

        self.is_finished = self.is_goal_zone()

        self.log_drone_zone()

        return True

    def move_towards_restricted_zone(
        self,
        conn: Edge,
        next_zone: Node,
    ) -> bool:
        """
        Move into a restricted zone.

        Both the connection and the destination zone must already
        be reserved by this drone.
        """

        if not self.has_reserved_next_move(conn, next_zone):
            return False

        # Leave current zone.
        self.curr_zone.remove_drone(self.id)

        # Enter restricted zone.
        self.curr_zone = next_zone

        self.current_posi += 1

        # The connection is no longer needed after entering the zone.
        conn.remove_drone(self.id)

        self.curr_conn = None

        self.is_finished = self.is_goal_zone()

        self.log_drone_zone()

        return True

    def has_reserved_next_move(
        self,
        conn: Edge,
        next_zone: Node,
    ) -> bool:
        return conn.check_drone(self.id) and next_zone.check_drone(self.id)

    def is_next_zone_restricted(self) -> bool:
        next_zone: Node | None = self.get_next_zone()

        if next_zone is None:
            return False

        return next_zone.typezone == Zonetype.RESTRICTED

    def get_next_zone(self) -> Node | None:
        next_pos: int = self.current_posi + 1

        if next_pos >= len(self.path.path):
            return None

        return self.path.path[next_pos][0]

    def get_next_connection(self) -> Edge | None:
        if self.current_posi >= len(self.path.path):
            return None

        return self.path.path[self.current_posi][1]

    def remove_drone_from_current_conn(self) -> None:
        if self.curr_conn is None:
            return

        if self.curr_conn.check_drone(self.id):
            self.curr_conn.remove_drone(self.id)

        self.curr_conn = None

    def is_goal_zone(self) -> bool:
        return self.curr_zone == self.goal

    def log_drone_zone(self) -> None:
        DroneLogger.show_zone(
            self.id,
            self.curr_zone.name,
            self.curr_zone.color,
        )

    def __str__(self) -> str:
        return f"D{self.id}-{self.curr_zone.name}"


class Simulation:
    def __init__(
        self,
        graph: Graph,
        algo: Djkstra,
    ) -> None:
        self.graph: Graph = graph

        self.shortest_paths: list[Path] = algo.find_all_shortes_paths()

        self.drones: list[Drone] = self.set_drones()

        self.reserved_drones: list[Drone] = []
        self.moved_drones: list[Drone] = []

        self.turns: int = 1

    def run(self) -> None:
        self.log_drones_start()

        all_finished: bool = False

        while not all_finished:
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
                drone.remove_drone_from_current_conn()
            self.turns += 1
            all_finished = self.all_drones_finished()
        print(self.turns - 1)

    def all_drones_finished(self) -> bool:
        for drone in self.drones:
            if not drone.is_finished:
                return False
        return True

    def set_drones(self) -> list[Drone]:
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
        for drone in self.drones:
            drone.log_drone_zone()
        print()
