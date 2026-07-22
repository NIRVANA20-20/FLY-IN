import sys
import time
import enum
import re
from typing import Tuple, List
from read_file import Readfile, Line
from typing import Tuple
from abc import abstractmethod, ABC


class Zonetype(Enum):
    NORMAL = auto()
    RESTRICTED = auto()
    PRIORITY = auto()
    BLOCKED = auto()


class Parser(ABC):
    def __init__(self, line: Line):
        self.line = line

    @abstractmethod
    def parser(self): ...


class DroneParser(Parser):

    def __init__(self, line: Line):
        self.line_parse: Line = line
        self.parser()

    def parser(self):
        pattern = re.compile(r"^(nbr_drones:)\s+(-?\d+)")
        if not pattern.match(self.line_parse.line):
            raise ValueError(f"the line {self.line.line_number} is not valid")
        index_start_parse = self.line_parse.line.index(":")
        self.nbr_drones = int(self.line_parse.line[index_start_parse:])


class Zonedataparse(Parser):

    def __init_(self, line: Line):
        self.line_parse = line
        self.name: str
        self.coordone: Tuple
        self.parser()

    def parser(self):
        pattern = re.compile(r"^(start_hub|end_hub|hub):\s[\S+]+\s(\S+)\s(\S+)$")
        if not pattern.match(self.line_parse.line):
            raise ValueError(f"the line {self.line.line_number} is not valid")
        index_start_parse = self.line_parse.line.index(":")
        part_of_line = self.line_parse.line[index_start_parse:]
        split_data = part_of_line.split()
        if len(split_data) != 3:
            raise ValueError(f"the line {self.line.line_number} is not valid")
        self.name = split_data[0].strip()
        if not self.__get_coordone_zone(split_data[1:]):
            raise ValueError(f"the line {self.line.line_number} is not valid")

    def __get_coordone_zone(self, content: List) -> bool:
        if not content[0].isdigit() or not content[1].isdigit():
            return False
        self.coordone = (int(content[0]), int(content[1]))


class Metadataparser(Parser):

    def __init__(self, line_parse: Line):
        self.line_parse: Line = line_parse
        self.color = None
        self.zone: Zonetype = Zonetype.NORMAL
        self.max_drones = 1

    def parser(self):
        pattern = re.compile(r"(\[.*\]))?$")
        if not pattern.match(self.line_parse.line):
            raise ValueError(f"the line {self.line.line_number} is not valid")
