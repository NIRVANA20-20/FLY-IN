from line import Line
from enum_type import Linetype
from read_file import ReadFile
from hub_parser import Hubparser, Starthubparser, Endhubparser, Nbdrones, Connectionparser
import sys


class Parser:
    def __init__(self, line: Line) -> None:
        self.line: Line = line

    def parse_line(self) -> Line | None:
        match self.line.line_type:
            case Linetype.NB_DRONES:
                return Nbdrones(self.line.line, self.line.line_number)
            case Linetype.HUB:
                return Hubparser(self.line.line, self.line.line_number)
            case Linetype.START_HUB:
                return Starthubparser(self.line.line, self.line.line_number)
            case Linetype.END_HUB:
                return Endhubparser(self.line.line, self.line.line_number)
            case Linetype.CONNECTION:
                return Connectionparser(self.line.line, self.line.line_number)


class Builder:
    def __init__(self, file_name: str) -> None:
        self.read: ReadFile = ReadFile(file_name)

    def build(self) -> None:
        for line in self.read.read_file():
            if line:
                Parser(line).parse_line()

try:

    b = Builder(sys.argv[1])
    b.build()

except ValueError as e:
    print(e)

