raw_data = r""""""

import json
import re

pattern = re.compile(
    r"^acc = (?:acc \+ (?P<add>-?\d+)|(?P<sub>-?\d+) - acc)"
    r"(?: if acc (?P<cmp>[<>!=]=?) (?P<thresh>-?\d+)(?: else acc)?)?$"
)

operations = []

for line in raw_data.strip().splitlines():
    line = line.strip()
    if not line:
        continue

    m = pattern.match(line)
    if not m:
        raise ValueError(f"Unexpected line format: {line}")

    if m.group("add") is not None:
        entry = {"op": "add", "value": int(m.group("add"))}
    else:
        entry = {"op": "sub_from", "value": int(m.group("sub"))}

    if m.group("cmp") is not None:
        entry["condition"] = {
            "operator": m.group("cmp"),
            "threshold": int(m.group("thresh"))
        }

    operations.append(entry)

with open("data.json", "w") as f:
    json.dump(operations, f, indent=2)
