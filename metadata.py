from typing_extensions import override
from enum_type import Zonetype, Linetype
from errors import ValidationError
import re


class Metadata:
    """Base class for metadata parsed from a line.

    Holds the raw metadata string (or None) and the originating line number.
    """

    def __init__(self, line: str | None, line_number: int) -> None:
        """Initialize base metadata state.

        Args:
            line: Raw metadata text or `None` when metadata is absent.
            line_number: Line number used for error reporting.
        """
        self.line: str | None = line
        self.line_number: int = line_number


class Metadatahub(Metadata):
    """Parsed metadata associated with a hub definition.

    Populates `zone`, `color` and `max_drones` based on the optional
    metadata string supplied with a hub line. Performs validation and
    converts values into the appropriate types or enums.
    """

    def __init__(
        self, line: str | None, line_number: int, line_type: Linetype
    ) -> None:  # args of Metadatahub
        """Initialize hub metadata and parse the provided value string.

        Args:
            line: Raw metadata text or `None` when metadata is absent.
            line_number: Line number used for error reporting.
            line_type: Type of hub line that owns this metadata.
        """
        super().__init__(line, line_number)
        self.line_type: Linetype = line_type
        self.zone: Zonetype = Zonetype.NORMAL
        self.color: str = "White"
        self.max_drones: int | float = self.__check_if_zone_is_start_or_end()
        self.__pattern = re.compile(
            r"^(?P<key>zone|color|max_drones)=(?P<value>\S+)$"
        )  # regex pattern
        self.__parser()

    @override
    def __str__(self) -> str:
        """Return a readable summary of the parsed hub metadata."""
        return (
            f"zone type {self.zone}"
            + f"color {self.color} max_drones {self.max_drones}"
        )

    def __parser(self) -> None:
        """Validate and apply metadata when a value string is present."""
        if self.line is not None:
            self.check_is_valid_data(self.line)
            self.__set_value_metadata(self.line)

    def check_is_valid_data(self, line: str) -> None:
        """Validate the metadata tokens against the supported syntax.

        Args:
            line: Metadata string to validate.

        Raises:
            ValidationError: If any token does not match the expected
                ``key=value`` format.
        """
        for token in line.split():
            if not self.__pattern.match(token):
                raise ValidationError(
                    f"Invalid metadata '{token}' on line {self.line_number}."
                )

    def __check_if_zone_is_start_or_end(self) -> float | int:
        """Return the default capacity for start and end hubs."""
        list_check: list[Linetype] = [Linetype.START_HUB, Linetype.END_HUB]
        if self.line_type in list_check:
            return float("inf")
        return 1

    def __set_value_metadata(self, line: str) -> None:
        """Apply each parsed metadata key to the current object."""
        match: list[tuple[str, str]] = re.findall(
            r"(\w+)=(?P<value>\S+)", line
        )  # check match
        for key, value in match:
            match key:
                case "zone":
                    self.__set_zone(value)
                case "color":
                    self.__set_color(value)
                case "max_drones":
                    self.__set_max_drone(value)
                case _:
                    raise ValidationError(
                        f"Invalid metadata key '{key}' on line "
                        + f"{self.line_number}."
                    )

    def __set_zone(self, value: str) -> None:
        """Set the hub zone type from a metadata value."""

        match value:
            case "normal":
                self.zone = Zonetype.NORMAL
            case "restricted":
                self.zone = Zonetype.RESTRICTED
            case "priority":
                self.zone = Zonetype.PRIORITY
            case "blocked":
                self.zone = Zonetype.BLOCKED
            case _:
                raise ValidationError(
                    f"Invalid zone type '{value}' on line {self.line_number}."
                )

    def __set_color(self, value: str) -> None:
        """Set the display color from a metadata value."""
        self.color = value

    def __set_max_drone(self, value: str) -> None:
        """Set the maximum drone count from a metadata value."""
        if not value.isdigit():
            raise ValidationError(
                f"Invalid max_drones value '{value}'"
                + f"on line {self.line_number}"  # invalid
            )
        self.max_drones = int(value)


class Metadataconnection(Metadata):
    """Parsed metadata for a connection line.

    Extracts the `max_link_capacity` integer from the optional metadata
    string and validates its format.
    """

    def __init__(self, line: str | None, line_number: int) -> None:
        """Initialize connection metadata and parse its capacity.

        Args:
            line: Raw metadata text or `None` when metadata is absent.
            line_number: Line number used for error reporting.
        """
        super().__init__(line, line_number)
        self.max_link_capacity: int = 1
        self.__pattern = re.compile(
            r"^(?P<key>max_link_capacity)=(?P<value>\S+)$"
        )  # regex pattern
        self.__parcer()

    @override
    def __str__(self) -> str:
        """Return a readable summary of the parsed connection metadata."""
        return f"max capacity  {self.max_link_capacity}"

    def __parcer(self) -> None:
        """Validate and apply connection metadata when present."""
        if self.line is not None:
            self.check_is_valid_data(self.line)
            self.__set_value_metadata(self.line)

    def check_is_valid_data(self, line: str) -> None:
        """Validate the connection metadata syntax.

        Args:
            line: Metadata string to validate.

        Raises:
            ValidationError: If the metadata does not match the expected
                ``max_link_capacity=value`` format.
        """
        if not self.__pattern.match(line):
            raise ValidationError(
                f"Invalid connection metadata on line {self.line_number}"
            )

    def __set_value_metadata(self, line: str) -> None:
        """Extract and store the connection capacity from metadata."""
        match: list[tuple[str, str]] = re.findall(r"(\w+)=(\d+)", line)
        if not match:
            raise ValidationError(
                f"Invalid metadata value on line {self.line_number}"
            )  # invalid metadata
        self.max_link_capacity = int(match[0][1])
