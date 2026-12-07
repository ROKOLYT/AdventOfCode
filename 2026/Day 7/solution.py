import json

with open('sequence.json', 'r') as f:
    data = json.load(f)

def solve(rules: list[list]) -> dict[str, tuple[int, int]]:
    map_dict = {}

    for rule in rules:
        if rule[0] == 'at':
            _, k, x, y = rule
            map_dict[k] = (x, y)

    progress = True
    while progress:
        progress = False
        for rule in rules:
            if rule[0] == 'from':
                _, k, req, dx, dy = rule
                if req in map_dict and k not in map_dict:
                    x, y = map_dict[req]
                    map_dict[k] = (x + dx, y + dy)
                    progress = True
                elif k in map_dict and req not in map_dict:
                    x, y = map_dict[k]
                    map_dict[req] = (x - dx, y - dy)
                    progress = True

            elif rule[0] == 'between':
                _, k, n1, n2 = rule
                if n1 in map_dict and n2 in map_dict and k not in map_dict:
                    x1, y1 = map_dict[n1]
                    x2, y2 = map_dict[n2]
                    map_dict[k] = ((x1 + x2) // 2, (y1 + y2) // 2)
                    progress = True
                elif k in map_dict and n1 in map_dict and n2 not in map_dict:
                    xm, ym = map_dict[k]
                    x1, y1 = map_dict[n1]
                    map_dict[n2] = (2 * xm - x1, 2 * ym - y1)
                    progress = True
                elif k in map_dict and n2 in map_dict and n1 not in map_dict:
                    xm, ym = map_dict[k]
                    x2, y2 = map_dict[n2]
                    map_dict[n1] = (2 * xm - x2, 2 * ym - y2)
                    progress = True

    return map_dict

import numpy as np

def solve_equations(rules: list[tuple]) -> dict[str, tuple[int, int]]:
    nodes = set()
    for rule in rules:
        if rule[0] == 'at':
            nodes.add(rule[1])
        elif rule[0] == 'from':
            nodes.update([rule[1], rule[2]])
        elif rule[0] == 'between':
            nodes.update([rule[1], rule[2], rule[3]])

    idx = {name: i for i, name in enumerate(nodes)}
    n = len(nodes)
    A = np.zeros((len(rules), n))
    bx = np.zeros(len(rules))
    by = np.zeros(len(rules))

    for row, rule in enumerate(rules):
        if rule[0] == 'at':
            _, k, x, y = rule
            A[row, idx[k]] = 1
            bx[row], by[row] = x, y
        elif rule[0] == 'from':
            _, k, req, dx, dy = rule
            A[row, idx[k]] = 1
            A[row, idx[req]] = -1
            bx[row], by[row] = dx, dy
        elif rule[0] == 'between':
            _, k, n1, n2 = rule
            A[row, idx[k]] = 2
            A[row, idx[n1]] = -1
            A[row, idx[n2]] = -1

    xs, _, _, _ = np.linalg.lstsq(A, bx, rcond=None)
    ys, _, _, _ = np.linalg.lstsq(A, by, rcond=None)

    return {name: (round(xs[i]), round(ys[i])) for name, i in idx.items()}

if __name__ == '__main__':
    coords = solve(data)
    print(coords.get('SHOVEL'))
    answer = solve_equations(data)
    print(answer['X'])
    