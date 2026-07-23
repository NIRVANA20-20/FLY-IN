import re


class Validator:

    @classmethod
    def check_if_data_is_valid(cls, data: str) -> bool:
        if data.startswith("nb_drones:"):
            return cls.__matches(cls.__drones_pattern(), data)
        if data.startswith(("start_hub:", "hub:", "end_hub:")):
            return cls.__matches(cls.__hub_pattern(), data)
        if data.startswith("connection:"):
            return cls.__matches(cls.__connection_pattern(), data)
        return False

    @classmethod
    def check_if_is_metadata(cls, data: str) -> bool:
        if data.startswith(("start_hub:", "hub:", "end_hub:", "connection:")):
            return cls.__search(cls.__metadata_pattern(), data)
        return False

    @classmethod
    def check_if_metadata_is_valid(cls, data: str) -> bool:
        if data.startswith(("start_hub:", "hub:", "end_hub:")):
            return cls.__matches(cls.__metadata_hub_pattern(), data)
        if data.startswith("connection:"):
            return cls.__matches(cls.__metadata_connection_pattern(), data)
        return False

    @staticmethod
    def __matches(pattern: re.Pattern, data: str) -> bool:
        if not pattern.match(data):
            return False
        return True

    @staticmethod
    def __search(pattern: re.Pattern, data: str) -> bool:
        if not pattern.search(data):
            return False
        return True

    @staticmethod
    def __drones_pattern() -> re.Pattern:
        return re.compile(r"^(nbr_drones:)\s+(-?\d+)")

    @staticmethod
    def __hub_pattern() -> re.Pattern:
        return re.compile(r"^(start_hub|hub|end_hub):\s[\S+]+\s(\S+)\s(\S+)$")

    @staticmethod
    def __connection_pattern() -> re.Pattern:
        return re.compile(r"^connection:\s+(?P<from>\S+)-(?P<to>\S+)")

    @staticmethod
    def __metadata_pattern() -> re.Pattern:
        return re.compile(r"\[.*\]$")

    @staticmethod
    def __metadata_hub_pattern() -> re.Pattern:
        return re.compile(r"^(?P<key>zone|color|max_drones)=(?P<value>\S+)$")

    @staticmethod
    def __metadata_connection_pattern() -> re.Pattern:
        return re.compile(r"^(?P<key>max_link_capacity)=(?P<value>\S+)$")


data = "hub: gate1"


# for token in data.split():
# print(re.match(r"^(?P<key>zone|color|max_drones)=(?P<value>\S+)$", token))

v = Validator()

my_data = dict(name=5)


print(my_data)
