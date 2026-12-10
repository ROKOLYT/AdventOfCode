import json
from collections import deque
import heapq

with open("data.json", "r") as f:
        data = json.load(f)

def split_grid(grid: list[str]) -> list[list[str]]:
    if not grid:
        return []

    rows = len(grid)
    cols = len(grid[0])

    split_cols = [
        col for col in range(cols)
        if all(grid[row][col] == '#' for row in range(rows))
    ]

    boundaries = [-1] + split_cols + [cols]
    subgrids = []

    for start, end in zip(boundaries, boundaries[1:]):
        if end - start > 1:
            subgrid = [row[start + 1 : end] for row in grid]
            subgrids.append(subgrid)

    return subgrids

def find_start(grid: list[str]) -> tuple[int, int]:
    for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '@':
                    return (i, j)
                
    return (0, 0)

def shortest_path_length(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0])

    start = find_start(grid)
    
    if not start:
        return -1

    queue = deque([(start[0], start[1], 0)])
    visited = {start}

    while queue:
        r, c, steps = queue.popleft()

        if grid[r][c] == "S":
            return steps

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if (nr, nc) not in visited and grid[nr][nc] != '#':
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps + 1))

    return -1

def solutionOne(data: list[list[str]]) -> int:
    grids = []
    for grid in data:
        grids.append(split_grid(grid))
        
    res = 1
    for subgrids in grids:
        steps = 0
        for subgrid in subgrids:
            steps += shortest_path_length(subgrid)
        
        res *= steps
        
    return res

"""
-------------------------- Part Two --------------------------
"""

def find_starts(grid: list[str]) -> tuple[tuple[int, int], ...]:
    starts = []
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '@':
                starts.append((i, j))
    return tuple(starts)

def dist_to_shelters(grid: list[str]) -> dict[tuple[int, int], int]:
    rows, cols = len(grid), len(grid[0])
    dist = {}
    queue = deque()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'S':
                dist[(r, c)] = 0
                queue.append((r, c))

    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
                if (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))

    return dist

def shortest_broadcast_length(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0])

    starts = find_starts(grid)
    if not starts:
        return -1

    dist = dist_to_shelters(grid)
    h0 = max(dist[p] for p in starts)

    pq = [(h0, h0, 0, starts)]
    best = {starts: 0}

    while pq:
        _, _, steps, positions = heapq.heappop(pq)

        if all(grid[r][c] == "S" for r, c in positions):
            return steps

        if steps > best[positions]:
            continue

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            next_positions = []
            for r, c in positions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
                    next_positions.append((nr, nc))
                else:
                    next_positions.append((r, c))

            next_state = tuple(next_positions)
            next_steps = steps + 1
            if next_steps < best.get(next_state, float('inf')):
                best[next_state] = next_steps
                h = max(dist[p] for p in next_state)
                heapq.heappush(pq, (next_steps + h, h, next_steps, next_state))

    return -1

def solutionTwo(data: list[list[str]]) -> int:
    res = 1
    for grid in data:
        res *= shortest_broadcast_length(grid)
    return res

if __name__ == "__main__":
    # answer = solutionOne(data)
    answer = solutionTwo(data)
    print(answer)