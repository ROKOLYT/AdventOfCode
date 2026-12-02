import json

with open("sequence.json", "r") as f:
    sequence = json.load(f)
    
def solutionPartOne(sequence: str) -> int:
    base = "roygbv"
    matrix = {
        p: {c: ((j - i) % 6) or 6 for j, c in enumerate(base)} for i, p in enumerate(base)
        }
    
    prev = 'r'
    answer = 0
    for curr in sequence:
        answer += matrix[prev][curr]
        prev = curr
    return answer
            
def solutionPartTwo(sequence: str) -> int:
    base = "roygbv"
    counts = {c: sequence.count(c) for c in base}
    
    curr = 0
    answer = 0
    
    for step in range(6):
        target = (-step) % 6
        c = base[target]
        
        if counts[c] > 0:
            jump = (target - curr) % 6 or 6
            answer += jump + 6 * (counts[c] - 1)
            curr = target
            
    return answer

if __name__ == '__main__':
    answer = solutionPartTwo(sequence)
    print(answer)
    