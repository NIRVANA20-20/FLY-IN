from enum import Enum


class AnsiColor(str, Enum):
    """ANSI escape sequences for a selection of terminal colors."""

    RESET = "\033[0m"
    BLACK = "\033[30m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BROWN = "\033[38;5;94m"
    MAROON = "\033[38;2;192;128;129m"
    ORANGE = "\033[38;5;208m"
    PURPLE = "\033[38;5;93m"
    GOLD = "\033[38;5;220m"
    DARKRED = "\033[38;5;88m"
    VIOLET = "\033[38;5;177m"
    CRIMSON = "\033[38;2;220;20;60m"
    LIME = "\033[38;5;118m"
    RAINBOW = "\033[38;5;201m"


class DroneLogger:
    """Utility for printing drone movements with colored zone names.

    The class provides helpers to print drone moves using ANSI color
    escape sequences mapped from human-friendly color names.
    """

    color_codes: dict[str, str] = {
        "red": AnsiColor.RED.value,
        "green": AnsiColor.GREEN.value,
        "blue": AnsiColor.BLUE.value,
        "yellow": AnsiColor.YELLOW.value,
        "purple": AnsiColor.PURPLE.value,
        "magenta": AnsiColor.MAGENTA.value,
        "cyan": AnsiColor.CYAN.value,
        "white": AnsiColor.WHITE.value,
        "black": AnsiColor.BLACK.value,
        "brown": AnsiColor.BROWN.value,
        "maroon": AnsiColor.MAROON.value,
        "orange": AnsiColor.ORANGE.value,
        "gold": AnsiColor.GOLD.value,
        "crimson": AnsiColor.CRIMSON.value,
        "violet": AnsiColor.VIOLET.value,
        "darkred": AnsiColor.DARKRED.value,
        "rainbow": AnsiColor.RAINBOW.value,
        "lime": AnsiColor.LIME.value,
    }

    @classmethod
    def show_move_zone(
        cls, drone_id: int, zone_name: str, zone_color: str
    ) -> None:  # show the moves
        """Print a drone move into a zone using the zone color.

        Args:
            drone_id: Identifier of the drone being logged.
            zone_name: Name of the destination zone.
            zone_color: Color name used to render the zone.
        """
        code = cls.get_color_code(zone_color)
        print(f"D{drone_id}-{code}{zone_name}", end=" ")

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
        start_code = cls.get_color_code(start_color)
        end_code = cls.get_color_code(end_color)
        print(f"D{drone_id}-", end="")
        print(f"{start_code}{start_zone}", end=f"{AnsiColor.WHITE}-")
        print(f"{end_code}{end_zone}", end=f"{AnsiColor.WHITE} ")

    @classmethod
    def get_color_code(cls, color_name: str) -> str:
        """Return the ANSI code for `color_name` or log unknown colors.

        If the color name is not mapped the method prints a warning and
        returns an empty string.
        """
        if color_name in cls.color_codes:
            return cls.color_codes[color_name]
        print("Unknown color", color_name)
        return ""
