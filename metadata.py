from typing_extensions import override
from parcer import Line
from enum_type import Zonetype, Linetype
import re


class Metadata:
    def __init__(self, line: Line) -> None:
        self.line_object: Line = line
        self.line: str = line.line
        self.line_number: int = line.line_number
        self.line_type: Linetype = line.line_type
        self.__pattern = re.compile(r"\[.*\]$")

    def parser_metadata(self):
        self.check_is_valid_data()
        if self.line_type is Linetype.CONNECTION:
            return Metadataconnection(self.line_object)
        else:
            return Metadatahub(self.line_object)

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(f"the line {self.line_number} is not valid")
        return None


class Metadatahub(Metadata):

    def __init__(self, line: Line) -> None:
        super().__init__(line)
        self.zone: Zonetype
        self.color: str
        self.max_drones: int
        self.__pattern = re.compile(r"^(?P<key>zone|color|max_drones)=(?P<value>\S+)$")
        self.parser()

    def parser(self) -> None:
        self.check_is_valid_data()
        self.set_value_metadata()

    @override
    def check_is_valid_data(self) -> None:
        for token in self.line.split():
            if not self.__pattern.match(token):
                raise ValueError(
                    f"the metadata in line {self.line_number}",
                    f"data {token} is not valid",
                )

    def set_value_metadata(self):
        match: list[tuple[str, str]] = re.findall(r"(\w+)=(\w+)", self.line)
        for key, value in match:
            match key:
                case "zone":
                    self.__set_zone(value)
                case "color":
                    self.__set_color(value)
                case "max_drones":
                    self.__set_max_drone(value)
                case _:
                    raise ValueError(
                        f"the metadata in line {self.line_number}",
                        f"data {key} is not valid",
                    )

    def __set_zone(self, value: str) -> None:

        match value:
            case "normal":
                self.zone = Zonetype.NORMAL
            case "restricted":
                self.zone = Zonetype.RESTRICTED
            case "priority":
                self.zone = Zonetype.PRIORITY
            case "blocked":
                self.zone = Zonetype.BLOCKED
            case _:
                raise ValueError(
                    f"the metadata in line {self.line_number}",
                    f"data {value} is not valid",
                )

    def __set_color(self, value: str):
        self.color = value

    def __set_max_drone(self, value: str):
        if not value.isdigit():
            raise ValueError(
                f"the metadata in line {self.line_number}",
                f"data {value} is not valid",
            )
        self.max_drones = int(value)


class Metadataconnection(Metadata):
    def __init__(self, line: Line) -> None:
        super().__init__(line)
        self.max_link_capacity: int
        self.__pattern = re.compile(r"^(?P<key>max_link_capacity)=(?P<value>\S+)$")

    def parcer(self):
        self.check_is_valid_data()
        self.set_value_metadata()

    @override
    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(f"the line {self.line_number} is not valid")
        return None

    def set_value_metadata(self):
        match: list[tuple[str, str]] = re.findall(r"(\w+)=(\d+)", self.line)
        if not match:
            raise ValueError(f"the metadata value in line {self.line_number} ot valid")
        self.max_link_capacity = int(match[0][1])
