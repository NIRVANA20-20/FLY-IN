
import sys

from parser import Parser

from dijkstra 


p = Parser(sys.argv[1])

p.read_and_parse()

print("nb of drones is : ", p.nbdrones)

print("info for start hub: ", p.starthub)

for name, hub in p.dict_hub.items():
    print(name, hub)

for name, connection in p.connection.items():
    print(name, connection)




