import json

seq = r""""""

with open('sequence.json', 'w') as f:
    json.dump(seq.strip().replace('[', '').replace(']', '').split(' '), f)