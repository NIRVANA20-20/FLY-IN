import sys
from collections.abc import Generator
import time
import enum
import re


class HubType(enum):
    HUB = (1,)
    START_HUB = (2,)
    END_HUB = 3


class Parcer:
    def __init__(self, file_name: str):
        self.file_name: str = file_name
        self.__line_pattern: str = re.compile(
            r"^((start_hub:|end_hub:|hub:|connection:)\s(\S+)\s(\S+)\s(\S+)(\[.*\]))?$"
        )

    @property
    def get_line_pattern(self):
        return self.__line_pattern

    def read_file(self) -> Generator[str | None]:
        with open(self.file_name, "r") as file:
            while True:
                content = file.readline()
                if not content:
                    break
                yield content
            yield None

    def check_data_forma(self, content: str):
        if self.get_line_pattern().match(content):
            return True
        else:
            return False

    def get_index_of_char(char: str, content: str):
        try:
            index_return = content.index(char)
        except ValueError:
            return None
        return index_return

    def type_data(self):
        object_data = []
        while True:
            data = self.read_file()
            if not self.check_data_forma(data):
                raise ValueError("error in forma data")
            index = self.get_index_of_char(":", data)
            level_data = data[:index]
            match level_data:
                case "nb_drones":
                    object_data.apped(ManagerParcer.get_nb_drones(data))
                case _:
                    object_data.apped(ZoneData.get_data(data))


class ManagerParcer(Parcer):

    @classmethod
    def get_nb_drones(content: str):
        # TODO: regexe of "nb_drones: <number>" check if is matsh and convert the nbr to int and create dict to return
        split_content = content.split()
        if len(split_content) > 1:
            raise ValueError("Message")


class Metadata(Parcer):

    def __init__(self):
        pass

    # TODO: method for check forma and check if is item add
    # TODO: if is valid wee have to parce data and check qlt of data {THES METHOD RETURN DICT OF METADATA}


class ZoneData(Parcer):

    def __init__(self):
        pass

    # TODO: method for check forma and check if is item add
    # TODO: check if the data is valid and if is dabliceted raise error and {THES METHOD RETURN DICT OF ZoneData}


class Connection(Parcer):

    def __init_(self):
        pass

    # TODO: method for check forma and check if is item add
    # TODO: check if the data is valid and if is dabliceted raise error and {THES METHOD RETURN DICT of maxe zone}
    # TODO: link the zone by hes connect in node likedlist


p = Parcer("dddd")

line_pattern: str = r"^((start_hub:|end_hub|hub:|connection)\s(\S+)\s(\S+)\s(\S+)$"
mettadata_pattern = r"(\[.*\]))?"
test = "start_hub: name x y []"
index_left_bracket = test.index("[")
index_right_bracket = test.rindex("]")

line_pattern_regex = re.compile(line_pattern)
if re.search(mettadata_pattern, test):
    print("it has mettadata")
else:
    print("dont have mettadata")
print(line_pattern_regex.match(test))
line_partes = test.split()
print(line_partes)
