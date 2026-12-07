sequence = r"""
"""

import json

lines = sequence.strip().split("\n")
rules = []

for line in lines:
    root, rest = line.split(" is ")

    if rest.startswith("between "):
        n1, n2 = rest[8:].split(" and ")
        rules.append(["between", root, n1, n2])

    elif rest.startswith("at "):
        x, y = rest[3:].split(",")
        rules.append(["at", root, int(x), int(y)])

    else:
        coords, node = rest.split(" from ")
        dx, dy = coords.split(",")
        rules.append(["from", root, node, int(dx), int(dy)])

with open('sequence.json', 'w') as f:
    json.dump(rules, f)