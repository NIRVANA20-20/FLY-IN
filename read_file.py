from collections.abc import Generator
from parcer import Line


class ReadFile:

    def __init__(self, file_name: str):
        self.file_name: str = file_name
        self.line_number: int = 0

    def read_file(self) -> Generator[Line | None]:
        with open(self.file_name, "r") as file:
            for line in file.readline():
                line = line.strip()
                self.line_number += 1
                if not line or line.startswith("#"):
                    continue
                yield (Line(line, self.line_number))
            yield None
