import re
from enum_type import Linetype
from errors import ValidationError


class Line:
    """Representation of a single input line with detected type.

    The class determines the line type (nb_drones, start_hub, end_hub,
    hub, connection) during initialization and provides helpers to split
    data and metadata portions when present.
    """

    def __init__(self, line: str, line_number: int):
        self.line_number: int = line_number
        self.line: str = line
        self.line_type: Linetype
        self.__set_type_line()

    def __set_type_line(self) -> None:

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
        pattern = re.compile(r"\[.*\]$")
        if not pattern.search(self.line):
            return False
        return True

    def divide_data_into_pieces(self):
        """Split the line into (data, metadata) pieces.

        Returns a tuple where the first element is the data portion (text
        before any metadata) and the second element is the metadata string
        or `None` when metadata is not present.
        """
        if self.is_have_metadata():
            index_colon = self.line.index(":")
            index_right_square_bracket = self.line.rindex("]")
            index_left_square_bracket = self.line.rindex("[")
            return (
                self.line[index_colon + 1 : index_left_square_bracket].strip(),
                self.line[
                    index_left_square_bracket + 1 : index_right_square_bracket
                ].strip(),
            )
        else:
            set_index_colon = self.line.index(":")
            return (self.line[set_index_colon + 1 :].strip(), None)
