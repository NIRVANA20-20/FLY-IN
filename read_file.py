from enum import Enum, auto
from collections.abc import Generator


class Linetype(Enum):
    NBR_DRONES = auto()
    HUB = auto()
    START_HUB = auto()
    END_HUB = auto()
    CONNECTION = auto()


class Line:

    def __init__(self, line_number: int, line: str):
        self.line_number = line_number
        self.line = line
        self.line_type: Linetype
        self.__set_type_line()

    def __set_type_line(self):
        match self.line:
            case self.line.startswith("nb_drones:"):
                self.line_type = Linetype.NBR_DRONES
            case self.line.startswith("start_hub:"):
                self.line_type = Linetype.START_HUB
            case self.line.startswith("end_hub:"):
                self.line_type = Linetype.END_HUB
            case self.line.startswith("hub:"):
                self.line_type = Linetype.HUB
            case self.line.startswith("connection:"):
                self.line_type = Linetype.CONNECTION
            case _:
                raise ValueError(f"the line {self.line_number} is not valid\n")


class ReadFile:

    def __init__(self, file_name: str):
        self.file_name: str = file_name
        self.line_number: int = 0

    def read_file(self) -> Generator[Line | None]:
        while True:
            with open(self.file_name, "r") as file:
                if file:
                    line = file.readline()
                    line = line.strip()
                    self.line_number += 1
                    if not len(line) and line.startswith("#"):
                        continue
                    yield (Line(self.line_number, line))
            yield None
