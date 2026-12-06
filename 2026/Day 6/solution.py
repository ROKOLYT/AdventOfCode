import json

with open('data.json', 'r') as f:
    data = json.load(f)
    
def solutionMiddle(data: dict[int, list[int]]) -> int:
    graph = {int(k): set(v) for k, v in data.items()}
    frontier = {node for node, neighbors in graph.items() if len(neighbors) < 4}
    visited = set(frontier)
    
    while frontier:
        next_frontier = set()
        for node in frontier:
            for neighbour in graph[node]:
                if neighbour in visited:
                    continue
                
                visited.add(neighbour)
                next_frontier.add(neighbour)
                
        if not next_frontier:
            return next(iter(frontier))
        frontier = next_frontier
    
    return -1

def solutionID(data: dict[int, list[int]]) -> str:
    graph = {int(k): set(v) for k, v in data.items()}
    corner = next(n for n, nbrs in graph.items() if len(nbrs) == 2)
    row0 = [corner]
    visited = {corner}

    curr = next(iter(graph[corner]))
    row0.append(curr)
    visited.add(curr)

    while len(graph[curr]) == 3:
        curr = next(n for n in graph[curr] if n not in visited and len(graph[n]) < 4)
        row0.append(curr)
        visited.add(curr)

    size = len(row0)
    grid = [row0]

    for _ in range(1, size):
        prev_row = grid[-1]
        first = next(n for n in graph[prev_row[0]] if n not in visited)
        visited.add(first)
        row = [first]

        for c in range(1, size):
            nxt = next(n for n in (graph[prev_row[c]] & graph[row[c - 1]]) if n not in visited)
            visited.add(nxt)
            row.append(nxt)

        grid.append(row)
        

    pos = {grid[r][c]: (r, c) for r in range(size) for c in range(size)}

    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, x),
        lambda x, y: (-y, -x),
    ]

    for t in transforms:
        x1, y1 = t(*pos[1])
        dx, dy = 47 - x1, 30 - y1

        x2, y2 = t(*pos[2])
        x3, y3 = t(*pos[3])

        if (x2 + dx, y2 + dy) == (29, 59) and (x3 + dx, y3 + dy) == (56, 35):
            xt, yt = t(*pos[2026])
            return f"{xt + dx},{yt + dy}"

    return ""

if __name__ == '__main__':
    answer = solutionID(data)
    print(answer)