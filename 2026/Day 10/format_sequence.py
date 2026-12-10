sequence = r""""""

grids = [[] for _ in range(5)]

i = 0
for line in sequence.splitlines():
    if line == "":
        i += 1
        continue
    else:
        grids[i].append(line)

import json

with open("data.json", "w") as f:
    json.dump(grids, f)
