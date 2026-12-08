sequence = r""""""

import json

lines = sequence.strip().split('\n')
seed = lines[0][6:]
password_start = int(lines[1][16:])
password_length = int(lines[2][17:])

with open('data.json', 'w') as f:
    json.dump({
        "Seed": seed,
        "password_start": password_start,
        "password_length": password_length
    }, f)