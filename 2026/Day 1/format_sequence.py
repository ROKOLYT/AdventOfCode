ids = r"""
"""

import json
with open('ids.json', 'w') as f:
    json.dump(ids.strip().split('\n'), f)