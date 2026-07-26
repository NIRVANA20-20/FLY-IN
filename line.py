import re
from enum_type import Linetype


class Line:

    def __init__(self, line: str, line_number: int):
        self.line_number: int = line_number
        self.line: str = line
        self.line_type: Linetype
        self.__set_type_line()

    def __set_type_line(self) -> None:

        if self.line.startswith("nb_drones:"):
            self.line_type = Linetype.NBR_DRONES
        elif self.line.startswith("start_hub:"):
            self.line_type = Linetype.START_HUB
        elif self.line.startswith("end_hub:"):
            self.line_type = Linetype.END_HUB
        elif self.line.startswith("hub:"):
            self.line_type = Linetype.HUB
        elif self.line.startswith("connection:"):
            self.line_type = Linetype.CONNECTION
        else:
            raise ValueError(f"the line {self.line_number} is not valid\n")

    def check_is_line_valid(self) -> None:
        pass

    def is_have_metadata(self) -> bool:
        pattern = re.compile(r"\[.*\]$")
        if not pattern.search(self.line):
            return False
        return True

    def divide_data_into_pieces(self):
        if self.is_have_metadata():
            index_colon = self.line.index(":")
            index_left_square_bracket = self.line.index("[")
            index_right_square_bracket = self.line.index("]")
            return (
                self.line[index_colon:index_left_square_bracket]
                .strip(),
                self.line[index_left_square_bracket:index_right_square_bracket]
                .strip())
        else:
            set_index_colon = self.line.index(":")
            return (
                    self.line[set_index_colon:].strip(),
                    None)

