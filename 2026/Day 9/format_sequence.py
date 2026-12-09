sequence = r""""""

lines = sequence.strip().splitlines()
data = []
for line in lines:
    data.append(list(line))

import json

with open('sequence.json', 'w') as f:
    json.dump(data, f)