from emum_type import Zonetype


class Metadatahub:

    def set_zone_type(self, data: str) -> bool:
        match data:
            case "normal":
                self.zone = Zonetype.NORMAL
                return True

            case "restricted":
                self.zone = Zonetype.RESTRICTED
                return True

            case "priority":
                self.zone = Zonetype.PRIORITY
                return True

            case "blocked":
                self.zone = Zonetype.BLOCKED
                return True

            case _:
                return False

    def set_color(self, data: str) -> bool:
        pass

    def set_max_drones(self, data: str) -> bool:
        if not data.isdigit:
            return False
        self.max_drones = int(data.strip())


class Metadataconnection:

    def __init__(self, max_link_capacity: int):
        self.max_link_capacity = max_link_capacity
