import re
from enum_type import Linetype
from errors import ValidationError


class Line:
    """Representation of a single input line with detected type.

    The class determines the line type (nb_drones, start_hub, end_hub,
    hub, connection) during initialization and provides helpers to split
    data and metadata portions when present.
    """

    def __init__(self, line: str, line_number: int) -> None:
        """Initialize a raw input line.

        Args:
            line: The raw text of the line.
            line_number: The 1-based line number in the input file.
        """
        self.line_number: int = line_number
        self.line: str = line
        self.line_type: Linetype
        self.__set_type_line()

    def __set_type_line(self) -> None:
        """Detect and store the line type from its prefix."""

        if self.line.startswith("nb_drones:"):
            self.line_type = Linetype.NB_DRONES
        elif self.line.startswith("start_hub:"):
            self.line_type = Linetype.START_HUB
        elif self.line.startswith("end_hub:"):
            self.line_type = Linetype.END_HUB
        elif self.line.startswith("hub:"):
            self.line_type = Linetype.HUB
        elif self.line.startswith("connection:"):
            self.line_type = Linetype.CONNECTION
        else:
            raise ValidationError(f"Invalid line on line {self.line_number}\n")

    def is_have_metadata(self) -> bool:
        """Return True if this line includes a metadata bracket section.

        Metadata is expected at the end of the line enclosed in `[...]`.
        """
        pattern = re.compile(r"\[.*=.*\]$")
        return pattern.search(self.line) is not None

    def divide_data_into_pieces(self) -> tuple[str, str | None]:
        """Split the line into (data, metadata) pieces.

        Returns a tuple where the first element is the data portion (text
        before any metadata) and the second element is the metadata string
        or `None` when metadata is not present.
        """
        if self.is_have_metadata():
            index_colon = self.line.index(":")
            right_square_bracket = self.line.rindex("]")
            left_square_bracket = self.line.rindex("[")
            return (
                self.line[index_colon + 1:left_square_bracket].strip(),
                self.line[
                    left_square_bracket + 1:right_square_bracket
                ].strip(),  # metadata line
            )
        else:
            index_colon = self.line.index(":")
            return (self.line[index_colon + 1:].strip(), None)
