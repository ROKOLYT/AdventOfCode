sequence = r""""""

from collections import defaultdict
import json

lines = sequence.strip().split('\n')
data = defaultdict(list)

for line in lines:
    root_str, conns_str = line.split('-')
    root = int(root_str)
    connections = [int(num) for num in conns_str.split(',')]

    data[root].extend(connections)
    for connection in connections:
        data[connection].append(root)

with open('data.json', 'w') as f:
    json.dump(data, f)