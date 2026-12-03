import json

with open("sequence.json", "r") as f:
    sequence = json.load(f)
    
def solutionSquares(sequence: list[str]) -> int:
    rows, cols = len(sequence), len(sequence[0])
    
    def check(i: int, j: int) -> int:
        """
        returns the amout of squares that can be made if top left corner is i, j
        """
        
        if sequence[i][j] != '#':
            return 0
        
        squares = 0
        max_k = min(rows - i, cols - j)
        for k in range(1, max_k):
            corners = [(i, j + k), (i + k, j), (i + k, j + k)]
            if all(sequence[r][c] == '#' for r, c in corners):
                squares += 1
                
        return squares
    
    answer = 0
    
    for i in range(rows - 1):
        for j in range(cols - 1):
            answer += check(i, j)
            
    return answer

def solutionSquaresRotation(sequence: list[str]) -> int:
    rows, cols = len(sequence), len(sequence[0])
    
    def check(i: int, j: int) -> int:
        """
        returns the amount of squares that can be made if the top-left corner is i, j
        """
        
        squares = 0
        max_k = min(rows - i, cols - j)
        for k in range(1, max_k):
            for r in range(k):
                corners = [
                    (i, j + r),
                    (i + r, j + k),
                    (i + k, j + k - r),
                    (i + k - r, j),
                ]
                if all(sequence[row][col] == '#' for row, col in corners):
                    squares += 1

        return squares
    
    answer = 0
    
    for i in range(rows - 1):
        for j in range(cols - 1):
            answer += check(i, j)
            
    return answer

def testSolutionSquares():
    # --- Maps with 1 square ---
    test_sequence1 = [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#"
    ]
    assert solutionSquares(test_sequence1) == 1, f"Expected 1, got {solutionSquares(test_sequence1)}"

    test_sequence2 = [
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        "....."
    ]
    assert solutionSquares(test_sequence2) == 1, f"Expected 1, got {solutionSquares(test_sequence2)}"

    test_sequence3 = [
        ".....",
        ".....",
        ".##..",
        ".##..",
        "....."
    ]
    assert solutionSquares(test_sequence3) == 1, f"Expected 1, got {solutionSquares(test_sequence3)}"

    test_sequence4 = [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#"
    ]
    assert solutionSquares(test_sequence4) == 1, f"Expected 1, got {solutionSquares(test_sequence4)}"

    # --- Maps with 2 squares ---
    test_sequence5 = [
        "#..#",
        ".##.",
        ".##.",
        "#..#"
    ]
    assert solutionSquares(test_sequence5) == 2, f"Expected 2, got {solutionSquares(test_sequence5)}"

    test_sequence6 = [
        "#...#",
        ".....",
        "..#.#",
        ".....",
        "#.#.#"
    ]
    assert solutionSquares(test_sequence6) == 2, f"Expected 2, got {solutionSquares(test_sequence6)}"

    test_sequence7 = [
        "#...#..",
        ".......",
        "..#...#",
        ".......",
        "#...#..",
        ".......",
        "..#...#"
    ]
    assert solutionSquares(test_sequence7) == 2, f"Expected 2, got {solutionSquares(test_sequence7)}"

    test_sequence8 = [
        ".##..",
        ".##.#",
        ".....",
        "#.##.",
        "..##."
    ]
    assert solutionSquares(test_sequence8) == 2, f"Expected 2, got {solutionSquares(test_sequence8)}"

    # --- Map with 5 squares ---
    test_sequence9 = [
        "#.#.#",
        ".....",
        "#.#.#",
        ".....",
        "#.#.#"
    ]
    assert solutionSquares(test_sequence9) == 5, f"Expected 5, got {solutionSquares(test_sequence9)}"

    # --- Map with 30 squares ---
    test_sequence10 = [
        "#####",
        "#####",
        "#####",
        "#####",
        "#####"
    ]
    assert solutionSquares(test_sequence10) == 30, f"Expected 30, got {solutionSquares(test_sequence10)}"

def testSolutionSquaresRotation():
    # --- Maps with 1 square ---
    test_sequence1 = [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#"
    ]
    assert solutionSquaresRotation(test_sequence1) == 1, f"Expected 1, got {solutionSquaresRotation(test_sequence1)}"

    test_sequence2 = [
        ".#...",
        "....#",
        ".....",
        "#....",
        "...#."
    ]
    assert solutionSquaresRotation(test_sequence2) == 1, f"Expected 1, got {solutionSquaresRotation(test_sequence2)}"

    test_sequence3 = [
        "..#..",
        ".....",
        "#...#",
        ".....",
        "..#.."
    ]
    assert solutionSquaresRotation(test_sequence3) == 1, f"Expected 1, got {solutionSquaresRotation(test_sequence3)}"

    test_sequence4 = [
        "....#..",
        ".......",
        "#......",
        ".......",
        "......#",
        ".......",
        "..#...."
    ]
    assert solutionSquaresRotation(test_sequence4) == 1, f"Expected 1, got {solutionSquaresRotation(test_sequence4)}"

    # --- Maps with 6 squares ---
    test_sequence5 = [
        "#..#..#",
        ".......",
        ".......",
        "#..#..#",
        ".......",
        ".......",
        "#..#..#"
    ]
    assert solutionSquaresRotation(test_sequence5) == 6, f"Expected 6, got {solutionSquaresRotation(test_sequence5)}"

    test_sequence6 = [
        "..#....",
        "....#..",
        ".#....#",
        "...#...",
        "#....#.",
        "..#....",
        "....#.."
    ]
    assert solutionSquaresRotation(test_sequence6) == 6, f"Expected 6, got {solutionSquaresRotation(test_sequence6)}"

    # --- Map with 5 squares ---
    test_sequence7 = [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#"
    ]
    assert solutionSquaresRotation(test_sequence7) == 5, f"Expected 5, got {solutionSquaresRotation(test_sequence7)}"

    # --- Map with 196 squares ---
    test_sequence8 = [
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######"
    ]
    assert solutionSquaresRotation(test_sequence8) == 196, f"Expected 196, got {solutionSquaresRotation(test_sequence8)}"

if __name__ == '__main__':
    answer = solutionSquaresRotation(sequence)
    print(answer)
    
    
        
        
        