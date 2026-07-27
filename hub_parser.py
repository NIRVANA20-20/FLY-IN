import re
from typing import override
from line import Line
from metaclass import Singleton
from metadata import Metadata, Metadatahub, Metadataconnection


class Nbdrones(Line, metaclass=Singleton[Line]):

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.nb_drones: int
        self.__pattern = re.compile(r"^(nb_drones:)\s+(-?\d+)$")
        self.parse()

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(
                    f"the nb_drones data in line {self.line_number} is not valid"
                    )
        return None

    def parse(self) -> None:
        self.check_is_valid_data()
        nb_drones, _ = self.divide_data_into_pieces()
        if not nb_drones.isdigit():
            raise ValueError(
                    f"the nb_drones in line {self.line} shold be integer"
                    )
        self.nb_drones = int(nb_drones)


class Hubparser (Line):
    _instance_name_attr: list[str] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadata
        self.__pattern = re.compile(
                r"^(start_hub|hub|end_hub):\s[\S+]+\s(\S+)\s(\S+)"
                )
        self.parse()

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(
                    f"the hub data in line {self.line_number} is not valid"
                    )
        return None

    def parse(self) -> None:
        self.check_is_valid_data()
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        if line_part_metadata:
            self.__parse_part_two(line_part_metadata)

    def __parse_part_one(self, data: str) -> None:
        pattern = re.compile(r"[\S+]+\s(\S+)\s(\S+)$")
        if not pattern.match(data):
            raise ValueError(f"the base data in line {self.line_number} is not valid")
        split_data: list[str] = re.split(r"\s", data)
        self.name = split_data[0]
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line_number} has (x,y) not valid")
        self.coordone = (int(split_data[1]), int(split_data[2]))

    def __parse_part_two(self, data: str) -> None:
        self.metadata = Metadatahub(data, self.line_number)

    @classmethod
    def check_duplicate(cls, name: str, line_number: int):
        if name in cls._instance_name_attr:
            raise ValueError(f"this data is in line {line_number} is duplicate")
        cls._instance_name_attr.append(name)


class Starthubparser(Hubparser, metaclass=Singleton["Line"]):

    _instance_name_attr: list[str] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadata
        self.parse()

    @override
    def parse(self) -> None:
        super().parse()

    @classmethod
    @override
    def check_duplicate(cls, name: str, line_number: int):
        super().check_duplicate(name, line_number)


class Endhubparser(Hubparser, metaclass=Singleton["Line"]):

    _instance_name_attr: list[str] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadata
        self.parse()
        Endhubparser.check_duplicate(self.name, self.line_number)

    @override
    def parse(self) -> None:
        super().parse()

    @classmethod
    @override
    def check_duplicate(cls, name: str, line_number: int):
        super().check_duplicate(name, line_number)


class Connectionparser(Line):

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.zone_connected: dict[str, str] = {}
        self.metadata: Metadata
        self.__pattern = re.compile(
                r"^connection:\s+(?P<from>\S+)-(?P<to>\S+)"
                )
        self.parse()

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(
                    f"the connection data in line {self.line_number} is not valid"
                    )
        return None

    def parse(self) -> None:
        self.check_is_valid_data()
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        if line_part_metadata:
            self.__parse_part_two(line_part_metadata)

    def __parse_part_one(self, data: str) -> None:
        split_data: list[str] = re.split(r"-", data)
        if len(split_data) != 2:
            raise ValueError(
                    f"the connection in line {self.line_number} is not valid"
                    )
        self.zone_connected["zone1"] = split_data[0]
        self.zone_connected["zone2"] = split_data[1]

    def __parse_part_two(self, data: str) -> None:
        self.metadata = Metadataconnection(data, self.line_number)
















