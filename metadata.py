from enum_type import Zonetype
from typing import override
import re


class Metadata:
    def __init__(self, line: str, line_number: int) -> None:
        self.line: str = line
        self.line_number: int = line_number
        self.__pattern = re.compile(r"\[.*\]$")

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(f"the line {self.line_number} is not valid")
        return None


class Metadatahub(Metadata):

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.zone: Zonetype = Zonetype.NORMAL
        self.color: str = "White"
        self.max_drones: int = 1
        self.__pattern = re.compile(
                r"^(?P<key>zone|color|max_drones)=(?P<value>\S+)$"
                )
        self.__parser()

    def __parser(self) -> None:
        self.check_is_valid_data()
        self.__set_value_metadata()

    @override
    def check_is_valid_data(self) -> None:
        for token in self.line.split():
            if not self.__pattern.match(token):
                raise ValueError(
                    f"the metadata in line {self.line_number}",
                    f"data {token} is not valid",
                )

    def __set_value_metadata(self):
        match: list[tuple[str, str]] = re.findall(r"(\w+)=(?P<value>\S+)",
                                                  self.line)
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
    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.max_link_capacity: int = 1
        self.__pattern = re.compile(
                r"^(?P<key>max_link_capacity)=(?P<value>\S+)$"
                )
        self.__parcer()

    def __parcer(self):
        self.check_is_valid_data()
        self.__set_value_metadata()

    @override
    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(
                    f"the metadata in line {self.line_number} is not valid"
                    )
        return None

    def __set_value_metadata(self):
        match: list[tuple[str, str]] = re.findall(r"(\w+)=(\d+)", self.line)
        if not match:
            raise ValueError(
                    f"the metadata value in line {self.line_number} ot valid"
                    )
        self.max_link_capacity = int(match[0][1])
