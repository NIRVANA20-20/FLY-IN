import sys
import time
from enum import Enum, auto
import re
from typing import Tuple, List
from read_file import Readfile, Line
from typing import Tuple
from abc import abstractmethod, ABC
from validator import Validator


class Zonetype(Enum):
    NORMAL = auto()
    RESTRICTED = auto()
    PRIORITY = auto()
    BLOCKED = auto()


class Parser(ABC):
    def __init__(self, line: Line):
        self.line = line
        self.validator = Validator()

    @abstractmethod
    def parser(self): ...


class DroneParser(Parser):

    def __init__(self, line: Line):
        super.__init__(line)
        self.parser()

    def parser(self):
        if not self.validator.check_if_data_is_valid(self.line_parse.line):
            raise ValueError(f"the line {self.line.line_number} is not valid")
        index_start_parse = self.line_parse.line.index(":")
        self.nbr_drones = int(self.line_parse.line[index_start_parse:])


class Zonedataparse(Parser):

    def __init_(self, line: Line):
        super.__init__(line)
        self.name: str
        self.coordone: Tuple
        self.parser()

    def parser(self):
        data = self.line.line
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

    def __parse_part_one(self, content: str) -> bool:
        if not self.validator.check_if_data_is_valid(content):
            raise ValueError(f"the line {self.line.line_number} is not valid")
        split_data = re.split(r"\s")
        self.name = split_data[0]
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line.line_number} has (x,y) not valid")
        self.coordone = (int(split_data[1]), int(split_data[2]))

    def __parse_part_two(self, content: str) -> bool:
        pass


class Metadataparser(Parser):

    def __init__(self, line_parse: Line):
        super.__init__(line)
        self.color = None
        self.zone: Zonetype = Zonetype.NORMAL
        self.max_drones = 1

    def parser(self):
        pattern = re.compile(r"(\[.*\]))?$")
        if not pattern.match(self.line_parse.line):
            raise ValueError(f"the line {self.line.line_number} is not valid")
