import json

sequence = r""""""

with open ("sequence.json", "w") as f:
    json.dump(sequence.strip().split('\n'), f)