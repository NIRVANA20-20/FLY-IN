import sys
from collections.abc import Generator
import time
import enum
import re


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

    @staticmethod
    def get_nb_drones(content: str):
        dict_return = {}
        pattern = r"^\s*(\d+)\s*$"
        if not re.match(pattern, content):
            raise ValueError("Message")
        dict_return["nb_drones"] = int(re.sub(r"\s+", "", content))
        return dict_return


class Metadata(Parcer):

    def __init__(self):
        pass

    @staticmethod
    def get_meta_data(content: str) -> dict:
        data = {
            "zone": "normal",
            "color": "none",
            "max_drones": 1,
        }
        optional = ["zone", "color", "max_drones"]
        pattern = r"(\[.*\]))?$"
        if not re.match(pattern, content):
            raise ValueError("Message")
        index: int = content.index("]")
        split_content: list[str] = re.split(r"[\s]+", content[1:index].strip())
        for item in split_content:
            split_item = item.split("=")
            if len(split_item) != 2:
                raise ValueError("Message")
            if split_item[0] not in optional or not split_item[1].isdigit():
                raise ValueError("Message")
            data[split_item[0]] = int(split_item[1])
        return data


class ZoneData(Parcer):

    def __init__(self):
        pass

    @staticmethod
    def get_zone_data(content: str):
        dict_return: dict = {}
        pattern = r"^(hub|start_hub|end_hub):\s+([A-Za-z_][A-Za-z0-9_]*)\s+(-?\d+)\s+(-?\d+)\s*$"
        if not re.match(pattern, content):
            raise ValueError("Message")
        index: int = content.index(":")
        split_content: list[str] = re.split(r"[\s]+", content[index + 1 :].strip())
        print(split_content)
        dict_return["type"] = content[:index]
        dict_return["name"] = split_content[0]
        dict_return["possition"] = tuple([int(split_content[1]), int(split_content[2])])
        return dict_return


class Connection(Parcer):

    def __init_(self):
        pass

    # TODO: method for check forma and check if is item add
    # TODO: check if the data is valid and if is dabliceted raise error and {THES METHOD RETURN DICT of maxe zone}
    # TODO: link the zone by hes connect in node likedlist


line = "hub: maze_a1 1 0 [[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]"

hub_pattern = r"^(hub|start_hub|end_hub):\s+([A-Za-z_][A-Za-z0-9_]*)\s+(-?\d+)\s+(-?\d+)\s*(?:\[(.*)\])?\s*$"

match = re.match(hub_pattern, line)

if match:
    metadata = match.group(5)

    data = {
        "zone": "normal",
        "color": "none",
        "max_drones": 1,
    }

    if metadata:
        for key, value in re.findall(r"(\w+)=([^\s]+)", metadata):
            if key == "max_drones":
                value = int(value)
            data[key] = value

    print(data)
