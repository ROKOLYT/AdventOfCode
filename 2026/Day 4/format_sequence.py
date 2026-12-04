sequence = r""""""

import json

with open("sequence.json", "w") as f:
    json.dump(sequence.strip().split("\n"), f)