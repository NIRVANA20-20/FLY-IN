


class NbrdronesParser(Line):

    def __init__(self, line: str, line_number: int):
        super().__init__(line, line_number)
        self.nbr_drones: int
        self.__pattern = re.compile(r"^(nbr_drones:)\s+(-?\d+)")

    def parser(self):
        self.__check_data_valid()
        index_start_parse: int = self.line.index(":")
        self.nbr_drones = int(self.line[index_start_parse:])

    def __check_data_valid(self):
        if not self.__pattern.match(self.line):
            raise ValueError(f"the line {self.line_number} is not valid")


class hubparse(Line):

    def __init__(self, line: str, line_number: int):
        self.parser()

    def parser(self):
        data = self.line
        if self.validator.check_if_is_metadata(data):

    def __parse_part_one(self, content: str) -> None:
        if not self.validator.check_if_data_is_valid(content):
            raise ValueError(f"the line {self.line_number} is not valid")

    def __parse_part_two(self, content: str):
        pass


class Parser(ABC):
    def __init__(self, line: Line):
        self.line = line
        self.validator = Validator()

    @abstractmethod
    def parser(self): ...
