import re
from typing import override
from line import Line
from metaclass import Singleton
from metadata import Metadata, Metadatahub, Metadataconnection


class Nbdrones(Line, metaclass=Singleton[Line]):

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.nb_drones: int
        self.__pattern = re.compile(r"^(nb_drones:)\s+(-?\S+)$")
        print("walid")
        self.parse()

    def __str__(self) -> str:
        return f"{self.nb_drones}"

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
        self.__check_if_name_is_valid()
        Hubparser.check_duplicate(self.name, self.line_number)

    def __str__(self) -> str:
        return f"{self.name} {self.coordone}"

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(
                    f"the hub data in line {self.line_number} is not valid"
                    )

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

    def __check_if_name_is_valid(self):
        if "-" or " " in self.name:
            raise ValueError(f"Zone names can use any valid characters except dashes and spaces line: {self.line_number}")

    @classmethod
    def check_duplicate(cls, name: str, line_number: int):
        print(name)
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


class Connectionparser(Line):

    _group_connection: list[tuple[str, str]] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.source_name: str
        self.destination_name: str
        self.metadata: Metadata
        self.__pattern = re.compile(
                r"^connection:\s+(?P<from>\S+)-(?P<to>\S+)"
                )
        self.parse()
        self.check_valid_connection()

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(
                    f"the connection data in line {self.line_number} is not valid"
                    )

    def check_valid_connection(self):
        if self.destination_name == self.source_name:
            raise ValueError(f"the connection in line {self.line_number} not valid")
        else:
            group: tuple[str, str] = (self.source_name, self.destination_name)
            if group in Connectionparser._group_connection:
                raise ValueError(f"connection is duplicate is line {self.line_number}")
            Connectionparser._group_connection.append(group)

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
        self.source_name = split_data[0]
        self.destination_name = split_data[1]

    def __parse_part_two(self, data: str) -> None:
        self.metadata = Metadataconnection(data, self.line_number)
















