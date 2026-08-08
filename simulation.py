from Enums import ZoneKeyType
from Graph import Graph, Edge, Node
from Path import Path
from Interfaces import ShortestPathAlgoInterface
from Log import Log


class Drone:

    def __init__(self, id: int, path: Path, goal: Node) -> None:
        self.id: int = id
        self.current_posi: int = 0
        self.path: Path = path
        self.goal: Node = goal
        self.curr_zone: Node = self.path[0].node
        self.curr_conn: Edge | None = None
        self.is_finished: bool = False

    def reserve_next_move(self) -> bool:
        next_zone: Node | None = self.get_next_zone()
        conn: Edge | None = self.path[self.current_posi].edge

        if next_zone is None or conn is None:
            return False

        if (
            next_zone.has_drone(self.id)
            or conn.has_drone(self.id)
            or not next_zone.is_available()
            or not conn.is_available()
        ):
            return False

        next_zone.add_drone(self.id)
        conn.add_drone(self.id)
        self.curr_conn = conn
        self.curr_zone.remove_drone(self.id)

        Log.log_drone_connection(
            self.id,
            self.curr_zone.name,
            next_zone.name,
            self.curr_zone.color,
            next_zone.color,
        )
        return True

    def move(self) -> bool:
        if self.is_finished:
            return False

        conn: Edge | None = self.path[self.current_posi].edge
        next_zone: Node | None = self.get_next_zone()

        if conn is None or next_zone is None:
            return False

        if self.is_next_zone_restricted():
            return self.move_towards_restricted_zone(next_zone)
        else:
            return self.move_towards_regular_zone(conn, next_zone)

    def move_towards_regular_zone(self, conn: Edge, next_zone: Node) -> bool:
        if self.curr_conn is None and conn.is_available():
            self.curr_zone.remove_drone(self.id)
            self.curr_conn = conn
            self.curr_conn.add_drone(self.id)

        if self.curr_conn is None or not next_zone.is_available():
            return False

        self.curr_zone = next_zone
        self.curr_zone.add_drone(self.id)
        self.current_posi = self.current_posi + 1
        self.is_finished = self.is_goal_zone()
        self.log_drone_zone()
        return True

    def move_towards_restricted_zone(self, next_zone: Node) -> bool:
        if (
            self.curr_conn is None
            or not self.curr_conn.has_drone(self.id)
            or not next_zone.has_drone(self.id)
        ):
            return False

        self.curr_zone = next_zone
        self.curr_conn.remove_drone(self.id)
        self.current_posi = self.current_posi + 1
        self.curr_conn = None
        self.is_finished = self.is_goal_zone()
        self.log_drone_zone()
        return True

    def is_next_zone_restricted(self) -> bool:
        next_zone: Node | None = self.get_next_zone()
        if next_zone is None:
            return False
        if next_zone.priority == ZoneKeyType.RESTRICTED:
            return True
        return False

    def get_next_zone(self) -> Node | None:
        if self.current_posi + 1 < len(self.path):
            return self.path[self.current_posi + 1].node
        return None

    def remove_drone_from_current_conn(self) -> None:
        if self.curr_conn is not None:
            self.curr_conn.remove_drone(self.id)
            self.curr_conn = None

    def is_goal_zone(self) -> bool:
        if self.goal == self.curr_zone:
            return True
        return False

    def log_drone_zone(self) -> None:
        Log.log_drone_zone(self.id, self.curr_zone.name, self.curr_zone.color)

    def __str__(self) -> str:
        return "D" + str(self.id) + "-" + self.curr_zone.name


class Simulation:

    def __init__(
        self, graph: Graph, shortest_paths_algo: ShortestPathAlgoInterface
    ) -> None:
        self.graph: Graph = graph
        self.shortest_paths: list[Path] = shortest_paths_algo.find_k_shortests_paths(
            self.graph
        )
        self.drones: list[Drone] = self.set_drones()
        self.reserved_drones: list[Drone] = []
        self.moved_drones: list[Drone] = []
        self.turns: int = 1

    def run(self) -> None:
        self.log_drones_start()

        all_finished: bool = False
        while not all_finished:
            for drone in self.drones:
                if (
                    drone.is_next_zone_restricted()
                    and drone not in self.reserved_drones
                    and drone.reserve_next_move()
                ):
                    self.reserved_drones.append(drone)
                    continue

                if drone.move():
                    if drone in self.reserved_drones:
                        self.reserved_drones.remove(drone)
                    self.moved_drones.append(drone)

            for drone in self.moved_drones:
                if drone not in self.reserved_drones:
                    drone.remove_drone_from_current_conn()

            print()
            self.turns = self.turns + 1

            all_finished = True
            for drone in self.drones:
                if not drone.is_finished:
                    all_finished = False
                    break

        print(self.turns - 1)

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
                self.graph.goal,
            )
            drones.append(drone)
        return drones

    def log_drones_start(self) -> None:
        for drone in self.drones:
            drone.log_drone_zone()
        print()
