import linecache
import re
from typing import tuple
from abc import abstractmethod, ABC
from validator import Validator
from enum_type import Linetype
from metadata import Metadata, Metadatahub, Metadataconnection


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


class Hubparcer (Line):
    def __init__(self, line: str, line_number: int):
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple
        self.metadata: Metadatahub
        self.__pattern = re.compile(r"^(start_hub|hub|end_hub):\s[\S+]+\s(\S+)\s(\S+)$") 

    def check_is_valid_data(self):
        if not self.__pattern.match(self.line):
            raise ValueError(f"the hub data in line {self.line_number} is not valid")
        return None

    def parse_data(self):
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        if line_part_metadata:
            self.__parse_part_two(line_part_metadata)

    def __parse_part_one(self, data: str) -> None:
        self.check_is_valid_data()
        split_data: list[str] = re.split(r"\s", data)
        self.name = split_data[0]
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line_number} has (x,y) not valid")
        self.coordone = (int(split_data[1]), int(split_data[2]))

    def __parse_part_two(self, data: str) -> None:
        self.metadata = Metadatahub(data, self.line_number)



