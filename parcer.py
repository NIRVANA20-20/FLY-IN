import re
from typing import Tuple
from read_file import Line
from abc import abstractmethod, ABC
from validator import Validator
from metadata import Metadatahub, Metadataconnection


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


class hubparse(Parser):

    def __init_(self, line: Line):
        super.__init__(line)
        self.name: str
        self.coordone: Tuple
        self.metadata: Metadatahub = Metadatahub()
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
        for token in content.split():
            if not self.validator.check_if_metadata_is_valid(token):
                raise ValueError(
                    f"the metadata in line {self.line.line_number}"
                    f" data {token} is not valid"
                )
        self.set_value_metadata(content)

    def set_value_metadata(self, content: str):
        for token in content.split():
            key, value = dict(token)
            match key:
                case "zone":
                    if not self.metadata.set_zone_time(value):
                        raise ValueError(
                            f"in line {self.line.line_number} "
                            f"the value {value} is invalid"
                        )
                case "color":
                    if not self.metadata.set_zone_time(value):
                        raise ValueError(
                            f"in line {self.line.line_number}"
                            f"the value {value} is invalid"
                        )

                case "max_drones":
                    if not self.metadata.set_max_drones(value):
                        raise ValueError(
                            f"in line {self.line.line_number} "
                            f"the value {value} is invalid"
                        )
