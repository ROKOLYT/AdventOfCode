import json

with open('sequence.json', 'r') as f:
    data = json.load(f)

def solution(data: list[list[str]]) -> int:
    times = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    shapes = {
        '|': (True, True, False, False),
        '-': (False, False, True, True),
        'F': (False, True, False, True),
        '7': (False, True, True, False),
        'L': (True, False, False, True),
        'J': (True, False, True, False),
    }
    rows, cols = len(data), len(data[0])

    def checkTile(i: int, j: int) -> bool:
        if data[i][j] != '.':
            return False

        top, bottom, left, right = 1, 1, 1, 1

        if i - 1 < 0 or data[i - 1][j] in ('#', '-', 'L', 'J'):
            top = 0
        elif data[i - 1][j] in ('|', 'F', '7'):
            top = 2

        if i + 1 >= rows or data[i + 1][j] in ('#', '-', 'F', '7'):
            bottom = 0
        elif data[i + 1][j] in ('|', 'L', 'J'):
            bottom = 2

        if j - 1 < 0 or data[i][j - 1] in ('#', '|', '7', 'J'):
            left = 0
        elif data[i][j - 1] in ('-', 'F', 'L'):
            left = 2

        if j + 1 >= cols or data[i][j + 1] in ('#', '|', 'F', 'L'):
            right = 0
        elif data[i][j + 1] in ('-', '7', 'J'):
            right = 2

        dirs = (top, bottom, left, right)
        possible = [
            key for key, req in shapes.items()
            if all((d != 0 if needed else d != 2) for d, needed in zip(dirs, req))
        ]

        if len(possible) == 1:
            data[i][j] = possible[0]
            return True

        return False

    progress = True
    while progress:
        progress = False
        for i in range(rows):
            for j in range(cols):
                if checkTile(i, j):
                    progress = True

    time = 0
    for i in range(rows):
        for j in range(cols):
            if data[i][j] in times:
                multiplier = 1 + i + 1000 * j
                time += times[data[i][j]] * multiplier

    return time

def testSolution():
    test_data = r"""..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

    grid = [list(line.strip()) for line in test_data.strip().splitlines()]
    answer = solution(grid)
    assert answer == 1853455, "Expected 1853455, got {}".format(answer)

if __name__ == '__main__':
    testSolution()
    print(solution(data))