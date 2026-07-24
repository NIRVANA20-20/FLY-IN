import re
from metadata import Metadatahub, Metadataconnection


token = " color=orang max_drones==8"


try:
    m = Metadatahub(token, 1)
    print(m.color)
    print(m.max_drones)
except ValueError as e:
    print(e)


match: list[tuple[str, str]] = re.findall(r"(\w+)=(\w+)", token)


match_dict = dict(match)


# print(dict(match))

# ey, value = dict(match)
