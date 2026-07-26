import re
from typing import override
from line import Line
from metaclass import Singleton
from metadata import Metadatahub
from hop_object import EndHub, StartHub, Hub


class Hubparcer (Line):
    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadatahub
        self.__pattern = re.compile(
                r"^(start_hub|hub|end_hub):\s[\S+]+\s(\S+)\s(\S+)$"
                )

    def check_is_valid_data(self):
        if not self.__pattern.match(self.line):
            raise ValueError(
                    f"the hub data in line {self.line_number} is not valid"
                    )
        return None

    def parse_data(self) -> Hub:
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        if line_part_metadata:
            self.__parse_part_two(line_part_metadata)
        return Hub(self.name,
                   self.coordone,
                   self.metadata)

    def __parse_part_one(self, data: str) -> None:
        self.check_is_valid_data()
        split_data: list[str] = re.split(r"\s", data)
        self.name = split_data[0]
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line_number} has (x,y) not valid")
        self.coordone = (int(split_data[1]), int(split_data[2]))

    def __parse_part_two(self, data: str) -> None:
        self.metadata = Metadatahub(data, self.line_number)


class Starthubparser(Hubparcer, metaclass=Singleton):

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadatahub

    @override
    def parse_data(self) -> StartHub:
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        if line_part_metadata:
            self.__parse_part_two(line_part_metadata)
        return StartHub(self.name, self.coordone, self.metadata)

    @override
    def __parse_part_one(self, data: str) -> None:
        self.check_is_valid_data()
        split_data: list[str] = re.split(r"\s", data)
        self.name = split_data[0]
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line_number} has (x,y) not valid")
        self.coordone = (int(split_data[1]), int(split_data[2]))

    @override
    def __parse_part_two(self, data: str) -> None:
        self.metadata = Metadatahub(data, self.line_number)


class Endhubparser(Hubparcer, metaclass=Singleton):

    def __init__(self, line: str, line_number: int) -> None:
        super().__init__(line, line_number)
        self.name: str
        self.coordone: tuple[int, int]
        self.metadata: Metadatahub

    @override
    def parse_data(self) -> EndHub:
        line_part_data, line_part_metadata = self.divide_data_into_pieces()
        self.__parse_part_one(line_part_data)
        if line_part_metadata:
            self.__parse_part_two(line_part_metadata)
        return EndHub(self.name, self.coordone, self.metadata)

    @override
    def __parse_part_one(self, data: str) -> None:
        self.check_is_valid_data()
        split_data: list[str] = re.split(r"\s", data)
        self.name = split_data[0]
        if not split_data[1].isdigit() and not split_data[2].isdigit():
            raise ValueError(f"in line {self.line_number} has (x,y) not valid")
        self.coordone = (int(split_data[1]), int(split_data[2]))

    @override
    def __parse_part_two(self, data: str) -> None:
        self.metadata = Metadatahub(data, self.line_number)


