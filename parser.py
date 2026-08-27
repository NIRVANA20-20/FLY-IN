from hub import EndHub, StartHub, Hub
from line import Line
from enum_type import Linetype
from read_file import ReadFile
from typing import cast
from parsers import (
    Hubparser,
    Starthubparser,
    Endhubparser,
    Nbdrones,
    Connectionparser,
)
from typing import TypeAlias
from errors import ConnectionError, DataError

ParsedLine: TypeAlias = Nbdrones | Hub | StartHub | EndHub | Connectionparser


class LineFactory:
    """Factory that converts a `Line` into a parsed domain object.

    Based on the detected `Linetype` of the provided `Line` instance this
    factory returns a parsed representation such as `Nbdrones`, `Hub`,
    `StartHub`, `EndHub` or `Connectionparser`.
    """

    def __init__(self, line: Line) -> None:
        """Initialize the factory for a parsed line.

        Args:
            line: The raw line wrapper to convert into a domain object.
        """
        self.line: Line = line

    def parse_line(self) -> ParsedLine:
        """Dispatch the wrapped line to the matching parser.

        Returns:
            The parsed domain object for the wrapped line.
        """
        match self.line.line_type:
            case Linetype.NB_DRONES:
                return Nbdrones(self.line.line, self.line.line_number)
            case Linetype.HUB:
                return Hubparser(self.line.line, self.line.line_number).parse()
            case Linetype.START_HUB:
                return Starthubparser(
                    self.line.line, self.line.line_number
                ).parse()  # Starthubparser parse
            case Linetype.END_HUB:
                return Endhubparser(
                    self.line.line, self.line.line_number
                ).parse()  # Endhubparser parse
            case Linetype.CONNECTION:
                return Connectionparser(self.line.line, self.line.line_number)


class Parser:
    """Top-level parser that reads an input file and builds parser objects.

    The `Parser` uses `ReadFile` to iterate over input lines and stores the
    parsed number of drones, hubs, start/end hubs and connections in
    attributes for later use by the graph builder.
    """

    def __init__(self, file_name: str) -> None:
        self.read: ReadFile = ReadFile(file_name)
        self.nbdrones: int = 0
        self.starthub: StartHub | None = None
        self.endhub: EndHub | None = None
        self.hubs: dict[str, Hub] = {}
        self.connection: dict[str, Connectionparser] = {}
        self.connection_cont: int = 0

    def read_and_parse(self) -> None:
        """Read input file lines and populate parser attributes.

        Iterates over the input stream and dispatches each line to the
        appropriate specialized parser, updating internal state.
        """
        for parse_line in self.read.read_file():
            if parse_line:
                match parse_line.line_type:
                    case Linetype.NB_DRONES:
                        self.__set_nb_drones(
                            cast(
                                Nbdrones, LineFactory(parse_line).parse_line()
                            )  # set nbdrones
                        )
                    case Linetype.HUB:
                        self.__set_hub(
                            cast(Hub, LineFactory(parse_line).parse_line())
                        )  # set hub
                    case Linetype.START_HUB:
                        self.__set_start_hub(
                            cast(
                                StartHub, LineFactory(parse_line).parse_line()
                            )  # set starthub
                        )
                    case Linetype.END_HUB:
                        self.__set_end_hub(
                            cast(EndHub, LineFactory(parse_line).parse_line())
                        )
                    case Linetype.CONNECTION:
                        self.__set_connection(
                            cast(
                                Connectionparser,
                                LineFactory(parse_line).parse_line(),
                            )  # set connection
                        )
        self.__check_connection_exist()

    def __set_nb_drones(self, nbdrones: Nbdrones) -> None:
        """Store the parsed number of drones."""
        self.nbdrones = nbdrones.nb_drones

    def __set_start_hub(self, starthub: StartHub) -> None:
        """Store the parsed start hub."""
        self.starthub = starthub

    def __set_end_hub(self, endhub: EndHub) -> None:
        """Store the parsed end hub."""
        self.endhub = endhub

    def __set_hub(self, hub: Hub) -> None:
        """Store a parsed intermediate hub by name."""
        self.hubs[hub.name] = hub

    def __set_connection(self, connection: Connectionparser) -> None:
        """Store a parsed connection after validating its endpoints."""
        self.__check_connection_issues(connection)
        self.connection_cont += 1
        self.connection[connection.name] = connection

    def __check_connection_issues(self, connection: Connectionparser) -> None:
        """Validate that both endpoints of a connection exist."""
        if not self.__check_if_name_of_connection_is_exist(
            connection.source_name, connection.line_number
        ):  # check source name
            raise ConnectionError(
                f"Error in line {connection.line_number}: "
                + f"source node [{connection.source_name}] does not exist"
            )
        if not self.__check_if_name_of_connection_is_exist(
            connection.destination_name, connection.line_number
        ):  # check destination name
            raise ConnectionError(
                f"Error in line {connection.line_number}: "
                + f"destination node [{connection.destination_name}] "
                + "does not exist"
            )

    def __check_if_name_of_connection_is_exist(
        self, name_connection: str, line_number: int
    ) -> bool:  # check if exixst
        """Return True when a connection endpoint exists in the parsed data.

        Args:
            name_connection: Hub name to validate.
            line_number: Line number used in error messages.

        Returns:
            True when the hub has already been defined.

        Raises:
            DataError: If the start hub, end hub or intermediate hubs are
                not yet fully defined.
        """

        if self.starthub and self.endhub and len(self.hubs):
            if name_connection == self.starthub.name:
                return True
            elif name_connection == self.endhub.name:
                return True
            elif name_connection in self.hubs.keys():
                return True
        else:
            raise DataError(
                f"Error in line {line_number}: "
                + "incomplete data. "
                + "You must define the hubs before creating connections."
            )
        return False

    def __check_connection_exist(self) -> None:
        """Ensure that at least one connection was parsed."""
        if self.connection_cont == 0:
            raise DataError(
                "Error: The map must have at least one connection."
            )  # connection not exist
