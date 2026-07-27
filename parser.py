from line import Line
from enum_type import Linetype
from hub_parser import Hubparser, Starthubparser, Endhubparser, Nbdrones, Connectionparser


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


try:
    test = "end_hub: loop_a 1 0 [color=orange max_drones=2]"
    test4 = "end_hub: loop_a 1 0 [color=orange max_drones=2]"
    test2 = "nb_drones: 25"
    test3 = "connection: final_torture2-final_torture3 [max_link_capacity=5]"

    line = Line(test3, 5)
    line2 = Line(test4, 8)

    p = Parser(line).parse_line()
    p = Parser(line2).parse_line()
except ValueError as e:
    print(e)

