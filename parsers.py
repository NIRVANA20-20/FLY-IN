import re
from typing import cast, Self
from typing_extensions import override
from enum_type import Linetype
from line import Line
from metadata import Metadatahub, Metadataconnection
from hub import Hub, StartHub, EndHub
from errors import ValidationError, DuplicateError


class Nbdrones(Line):
    """Parser for the `nb_drones` configuration line.

    Enforces the expected syntax and converts the parsed value to an
    integer stored in `self.nb_drones`.
    """

    _instance: Self | None = None

    def __new__(cls, line: str, line_number: int) -> Self:
        """Create or return the singleton instance.

        If an instance does not yet exist, one is created and returned.
        If an instance already exists a `DuplicateError` is raised. The
        second argument in `args` is used for reporting the line number
        in the error message.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        else:
            raise DuplicateError(f"Duplicate hub found on line {line_number}")
        return cls._instance

    def __init__(self, line: str, line_number: int) -> None:
        """Initialize the parser and immediately validate the line.

        Args:
            line: Raw `nb_drones` line.
            line_number: Line number used for error reporting.
        """
        super().__init__(line, line_number)
        self.nb_drones: int
        self.__pattern = re.compile(r"^(nb_drones:)\s+(-?\S+)$")
        self.parse()

    def check_is_valid_data(self) -> None:
        """Validate the `nb_drones` line syntax.

        Raises:
            ValidationError: If the input line does not match the expected
                pattern.
        """
        if not self.__pattern.match(self.line):
            raise ValidationError(
                f"Invalid nb_drones data on line {self.line_number}"
            )  # Invalid nb_drones
        return None

    def parse(self) -> None:
        """Validate and extract the number of drones from the line.

        On success this method sets `self.nb_drones` to the parsed integer
        value. Validation errors raise `ValidationError`.
        """
        self.check_is_valid_data()
        nb_drones, _ = self.divide_data_into_pieces()
        if nb_drones[0] == "+":
            nb_drones = nb_drones[1:]
        if not nb_drones.isdigit():
            raise ValidationError(
                f"nb_drones on line {self.line} must be an integer"
            )  # nb_drones is integer
        self.nb_drones = int(nb_drones)


class Hubparser(Line):
    """Parse hub, start_hub and end_hub definition lines.

    This parser validates the hub line format, extracts the name and
    coordinates, and attaches a `Metadatahub` instance when present.
    """

    _instance_name_attr: list[str] = []

    def __init__(self, line: str, line_number: int) -> None:
        """Initialize the hub parser for a single line.

        Args:
            line: Raw hub line.
            line_number: Line number used for error reporting.
        """
        super().__init__(line, line_number)
        self.hub: Hub = Hub()
        self.__pattern = re.compile(
            r"^(start_hub|hub|end_hub):\s[\S+]+\s(\S+)\s(\S+)"
        )  # regex pattern

    def check_is_valid_data(self) -> None:
        """Validate the base hub syntax.

        Raises:
            ValidationError: If the line does not match the expected hub
                syntax.
        """
        if not self.__pattern.match(self.line):
            raise ValidationError(
                f"Invalid hub data on line {self.line_number}"
            )  # Invalid hub data

    def parse(self) -> Hub:
        """Parse a hub definition line and populate a `Hub` instance.

        Validates the hub syntax, extracts the base fields (name and
        coordinates) and attaches parsed metadata via `Metadatahub`.
        Returns the populated `Hub` object.
        """
        self.check_is_valid_data()
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        self.__parse_part_two(line_part_metadata, self.line_type)
        return self.hub

    def __parse_part_one(self, data: str) -> None:
        """Parse and validate the hub name and coordinates."""
        pattern = re.compile(r"[\S+]+\s(\S+)\s(\S+)$")
        if not pattern.match(data):
            raise ValidationError(
                f"Invalid base hub on line {self.line_number}"
            )  # Invalid base hub
        split_data: list[str] = re.split(r"\s", data)
        self.hub.set_name_hub(split_data[0])
        Hubparser.check_duplicate(self.hub.name, self.line_number)
        if split_data[1][0] == "+" or split_data[1][0] == "-":
            split_data[1] = split_data[1][1:]
        if split_data[2][0] == "+" or split_data[2][0] == "-":
            split_data[2] = split_data[2][1:]
        if not split_data[1].isdigit() or not split_data[2].isdigit():
            raise ValidationError(
                f"Invalid coordinates (x, y) in line {self.line_number}"
            )
        self.hub.set_coordone((int(split_data[1]), int(split_data[2])))
        self.__check_if_name_is_valid()

    def __parse_part_two(self, data: str | None, line_type: Linetype) -> None:
        """Parse and attach the hub metadata section."""
        self.hub.set_metadata(Metadatahub(data, self.line_number, line_type))

    def __check_if_name_is_valid(self) -> None:
        """Reject hub names that contain disallowed dash characters."""
        if "-" in self.hub.name:
            raise ValidationError(
                "Hub names cannot contain dashes or spaces",
                f"line: {self.line_number}",
            )

    @classmethod
    def check_duplicate(cls, name: str, line_number: int) -> None:
        """Reject duplicate hub names within the parsed input."""
        if name in cls._instance_name_attr:
            raise DuplicateError(f"Duplicate hub name on line {line_number}")
        cls._instance_name_attr.append(name)


class Starthubparser(Hubparser):
    """Parser specialized for the single `start_hub` definition."""

    _instance_name_attr: list[str] = []
    _instance: Self | None = None

    def __new__(cls, line: str, line_number: int) -> Self:
        """Create or return the singleton instance.

        If an instance does not yet exist, one is created and returned.
        If an instance already exists a `DuplicateError` is raised. The
        second argument in `args` is used for reporting the line number
        in the error message.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        else:
            raise DuplicateError(f"Duplicate hub found on line {line_number}")
        return cls._instance

    def __init__(self, line: str, line_number: int) -> None:
        """Initialize the start-hub parser and its target object.

        Args:
            line: Raw start-hub line.
            line_number: Line number used for error reporting.
        """
        super().__init__(line, line_number)
        self.starthub: StartHub = StartHub()

    @override
    def parse(self) -> StartHub:
        """Parse and return the single `StartHub` instance.

        This delegates to the base `Hubparser.parse` implementation and
        casts the result to `StartHub`.
        """
        return cast(StartHub, super().parse())


class Endhubparser(Hubparser):
    """Parser specialized for the single `end_hub` definition."""

    _instance_name_attr: list[str] = []
    _instance: Self | None = None

    def __new__(cls, line: str, line_number: int) -> Self:
        """Create or return the singleton instance.

        If an instance does not yet exist, one is created and returned.
        If an instance already exists a `DuplicateError` is raised. The
        second argument in `args` is used for reporting the line number
        in the error message.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        else:
            raise DuplicateError(f"Duplicate hub found on line {line_number}")
        return cls._instance

    def __init__(self, line: str, line_number: int) -> None:
        """Initialize the end-hub parser and its target object.

        Args:
            line: Raw end-hub line.
            line_number: Line number used for error reporting.
        """
        super().__init__(line, line_number)
        self.endhub: EndHub = EndHub()

    @override
    def parse(self) -> EndHub:
        """Parse and return the single `EndHub` instance.

        This delegates to the base `Hubparser.parse` implementation and
        casts the result to `EndHub`.
        """
        return cast(EndHub, super().parse())


class Connectionparser(Line):
    """Parser for connection lines connecting two hubs.

    Validates the connection syntax, enforces uniqueness and extracts the
    optional connection metadata such as `max_link_capacity`.
    """

    _group_connection: list[tuple[str, str]] = []

    def __init__(self, line: str, line_number: int) -> None:
        """Initialize the connection parser and validate the line.

        Args:
            line: Raw connection line.
            line_number: Line number used for error reporting.
        """
        super().__init__(line, line_number)
        self.name: str
        self.source_name: str
        self.destination_name: str
        self.max_link_capacity: int = 1
        self.__pattern = re.compile(
            r"^connection:\s+(?P<from>\S+)-(?P<to>\S+)"
        )  # regex pattern
        self.parse()
        self.check_valid_connection()

    def check_is_valid_data(self) -> None:
        """Validate the base connection syntax.

        Raises:
            ValidationError: If the line does not match the expected
                connection syntax.
        """
        if not self.__pattern.match(self.line):
            raise ValidationError(
                f"Invalid connection data on line {self.line_number}"
            )  # Invalid connection

    def check_valid_connection(self) -> None:
        """Reject self-connections and duplicate connection pairs."""
        if self.destination_name == self.source_name:
            raise DuplicateError(
                f"Duplicate connection on line {self.line_number}"
            )  # Duplicate connection
        else:
            group: tuple[str, str] = (self.source_name, self.destination_name)
            if group in Connectionparser._group_connection:
                raise DuplicateError(
                    f"connection is duplicate is line {self.line_number}"
                )
            Connectionparser._group_connection.append(group)

    def parse(self) -> None:
        """Parse a connection line into its components and metadata.

        Extracts the connection endpoints, validates uniqueness and sets
        `self.max_link_capacity` from optional metadata.
        """
        self.check_is_valid_data()
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        self.__parse_part_two(line_part_metadata)

    def __parse_part_one(self, data: str) -> None:
        """Split the connection endpoints and store their names."""
        split_data: list[str] = re.split(r"-", data)
        if len(split_data) != 2:
            raise ValidationError(
                f"Invalid connection data on line {self.line_number}"
            )  # Invalid connection
        self.name = data
        self.source_name = split_data[0]
        self.destination_name = split_data[1]

    def __parse_part_two(self, data: str | None) -> None:
        """Parse optional connection metadata and store capacity."""
        metadata: Metadataconnection = Metadataconnection(
            data, self.line_number
        )  # args metadata
        self.max_link_capacity = metadata.max_link_capacity
