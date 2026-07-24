import re
from typing import tuple
from read_file import Line
from abc import abstractmethod, ABC
from validator import Validator
from metadata import Metadatahub, Metadataconnection
from enum_type import Linetype


class Line:

    def __init__(self, line: str, line_number: int):
        self.line_number: int = line_number
        self.line: str = line
        self.line_type: Linetype
        self.__set_type_line()

    def __set_type_line(self):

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


class NbrdronesParser(Line):

    def __init__(self, line: str, line_number: int):
        super().__init__(line, line_number)
        self.nbr_drones: int
        self.__pattern = re.compile(r"^(nbr_drones:)\s+(-?\d+)")

    def parser(self):
        self.__check_data_valid()
        index_start_parse: int = self.line.index(":")
        self.nbr_drones = int(self.line[index_start_parse:])

    def __check_data_valid(self):
        if not self.__pattern.match(self.line):
            raise ValueError(f"the line {self.line_number} is not valid")


class hubparse(Line):

    def __init__(self, line: str, line_number: int):
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple
        self.metadata: Metadatahub = Metadatahub()
        self.parser()

    def parser(self):
        data = self.line
        if self.validator.check_if_is_metadata(data):
            index_colon = data.index(":")
            index_left_square_bracket = data.index("[")
            index_right_square_bracket = data.index("]")
            self.__parse_part_one(data[index_colon:index_left_square_bracket].strip())
            self.__parse_part_two(
                data[index_left_square_bracket:index_right_square_bracket].strip()
            )
        else:
            set_index_colon = data.index(":")
            self.__parse_part_one(data[set_index_colon:].strip())

    def __parse_part_one(self, content: str) -> None:
        if not self.validator.check_if_data_is_valid(content):
            raise ValueError(f"the line {self.line_number} is not valid")
        split_data: list[str] = re.split(r"\s", content)
        self.name = split_data[0]
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line_number} has (x,y) not valid")
        self.coordone = (int(split_data[1]), int(split_data[2]))

    def __parse_part_two(self, content: str):
        pass


class Parser(ABC):
    def __init__(self, line: Line):
        self.line = line
        self.validator = Validator()

    @abstractmethod
    def parser(self): ...
