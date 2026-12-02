sequence = r""""""

import json
with open("sequence.json", "w") as f:
    json.dump(sequence.strip().replace('\n', ''), f)