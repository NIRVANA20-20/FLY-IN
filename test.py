import re
from metadata import Metadataconnection, Metadatahub


token = "max_link_capacity=d"

m = Metadataconnection(token, 5)

m.set_value_metadata()


match: list[tuple[str, str]] = re.findall(r"(\w+)=(\w+)", token)


match_dict = dict(match)


# print(dict(match))

# ey, value = dict(match)
