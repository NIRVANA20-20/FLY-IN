import re
from typing import cast
from typing_extensions import override
from line import Line
from metaclass import Singleton
from metadata import Metadatahub, Metadataconnection
from hup_object import Hub, StartHub, EndHub


class Nbdrones(Line, metaclass=Singleton["Nbdrones"]):

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.nb_drones: int
        self.__pattern = re.compile(r"^(nb_drones:)\s+(-?\S+)$")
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
            raise ValueError(f"the nb_drones in line {self.line} shold be integer")
        self.nb_drones = int(nb_drones)


class Hubparser(Line):
    _instance_name_attr: list[str] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.hub: Hub = Hub()
        self.__pattern = re.compile(r"^(start_hub|hub|end_hub):\s[\S+]+\s(\S+)\s(\S+)")

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(f"the hub data in line {self.line_number} is not valid")

    def parse(self) -> Hub:
        self.check_is_valid_data()
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        self.__parse_part_two(line_part_metadata)
        return self.hub

    def __parse_part_one(self, data: str) -> None:
        pattern = re.compile(r"[\S+]+\s(\S+)\s(\S+)$")
        if not pattern.match(data):
            raise ValueError(f"the base data in line {self.line_number} is not valid")
        split_data: list[str] = re.split(r"\s", data)
        self.hub.set_name_hub(split_data[0])
        Hubparser.check_duplicate(self.hub.name, self.line_number)
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line_number} has (x,y) not valid")
        self.hub.set_coordone((int(split_data[1]), int(split_data[2])))
        self.__check_if_name_is_valid()

    def __parse_part_two(self, data: str | None) -> None:
        self.hub.set_metadata(Metadatahub(data, self.line_number))

    def __check_if_name_is_valid(self):
        if "-" in self.hub.name:
            raise ValueError(
                "Zone names can use any valid characters except dashes and ",
                f"spaces line: {self.line_number}",
            )

    @classmethod
    def check_duplicate(cls, name: str, line_number: int):
        if name in cls._instance_name_attr:
            raise ValueError(f"this data is in line {line_number} is duplicate")
        cls._instance_name_attr.append(name)


class Starthubparser(Hubparser, metaclass=Singleton["Starthubparser"]):

    _instance_name_attr: list[str] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.starthub: StartHub = StartHub()

    @override
    def parse(self) -> StartHub:
        return cast(StartHub, super().parse())


class Endhubparser(Hubparser, metaclass=Singleton["Endhubparser"]):

    _instance_name_attr: list[str] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.endhub: EndHub = EndHub()

    @override
    def parse(self) -> EndHub:
        return cast(EndHub, super().parse())


class Connectionparser(Line):

    _group_connection: list[tuple[str, str]] = []

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.name: str
        self.source_name: str
        self.destination_name: str
        self.max_link_capacity: int = 1
        self.__pattern = re.compile(r"^connection:\s+(?P<from>\S+)-(?P<to>\S+)")
        self.parse()
        self.check_valid_connection()

    def check_is_valid_data(self) -> None:
        if not self.__pattern.match(self.line):
            raise ValueError(
                f"the connection data in line {self.line_number} is not valid"
            )

    @override
    def __str__(self):
        return (
            f"name {self.name} source {self.source_name}"
            f" destination_name {self.destination_name}"
            f" metadata {self.max_link_capacity}"
        )

    def check_valid_connection(self):
        if self.destination_name == self.source_name:
            raise ValueError(
                "the connection in line " + f"{self.line_number} not valid"
            )
        else:
            group: tuple[str, str] = (self.source_name, self.destination_name)
            if group in Connectionparser._group_connection:
                raise ValueError(
                    "connection is duplicate is line " + f"{self.line_number}"
                )
            Connectionparser._group_connection.append(group)

    def parse(self) -> None:
        self.check_is_valid_data()
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        self.__parse_part_two(line_part_metadata)

    def __parse_part_one(self, data: str) -> None:
        split_data: list[str] = re.split(r"-", data)
        if len(split_data) != 2:
            raise ValueError(
                "the connection in line" + f"{self.line_number} is not valid"
            )
        self.name = data
        self.source_name = split_data[0]
        self.destination_name = split_data[1]

    def __parse_part_two(self, data: str | None) -> None:
        metadata: Metadataconnection = Metadataconnection(data, self.line_number)
        self.max_link_capacity = metadata.max_link_capacity
