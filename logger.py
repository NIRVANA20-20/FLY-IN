from rich.console import Console


class DroneLogger:
    """Utility for printing drone movements with colored zone names."""

    console = Console()

    @classmethod
    def show_move_zone(cls, drone_id: int, zone_name: str, zone_color: str) -> None:
        """Print a drone move into a zone using the zone color.

        Args:
            drone_id: Identifier of the drone being logged.
            zone_name: Name of the destination zone.
            zone_color: Color name used to render the zone.
        """
        cls.console.print(
            f"D{drone_id}-",
            end="",
        )
        cls.console.print(
            zone_name,
            style=zone_color,
            end=" ",
        )

    @classmethod
    def show_move_conn(
        cls,
        drone_id: int,
        start_zone: str,
        end_zone: str,
        start_color: str,
        end_color: str,
    ) -> None:
        """Print a drone move across a connection with colored zones.

        Args:
            drone_id: Identifier of the drone being logged.
            start_zone: Name of the origin zone.
            end_zone: Name of the destination zone.
            start_color: Color name used for the origin zone.
            end_color: Color name used for the destination zone.
        """
        cls.console.print(f"D{drone_id}-", end="")

        cls.console.print(
            start_zone,
            style=start_color,
            end="-",
        )

        cls.console.print(
            end_zone,
            style=end_color,
            end=" ",
        )
