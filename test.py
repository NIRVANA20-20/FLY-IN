import re
from metadata import Metadatahub, Metadataconnection


token = " hub: restricted_tunnel1 4 0 [ldsfkjdslf]"

pattern = re.compile(r"^\s(start_hub|hub|end_hub):\s[\S+]+\s(\S+)\s(\S+)") 

if pattern.match(token):
    print("yes")



match: list[tuple[str, str]] = re.findall(r"(\w+)=(\w+)", token)


match_dict = dict(match)


# print(dict(match))

# ey, value = dict(match)
