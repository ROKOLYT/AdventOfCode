import json
import sys

sys.set_int_max_str_digits(900000)

with open('sequence.json', 'r') as f:
    sequences = json.load(f)
    
def solutionOne(sequences: list[str]) -> int:
    answer = set()
    for s1 in sequences:
        num = 0
        num = executeInstruction(num, s1)
        answer.add(num)
        
        base = num
        for s2 in sequences:
            num = base
            num = executeInstruction(num, s2)
            answer.add(num)
            
            base2 = num
            for s3 in sequences:
                num = base2
                num = executeInstruction(num, s3)
                answer.add(num)
                
    return sum(answer)

def solutionTwo(sequences: list[str]) -> int:
    answer = set([0])
    frontier = set([0])

    while frontier:
        next_frontier = set()
        for num in frontier:
            for instruction in sequences:
                next_num = executeInstruction(num, instruction)
                if next_num <= 9999 and next_num not in answer:
                    next_frontier.add(next_num)
        answer |= next_frontier
        frontier = next_frontier

    return sum(answer)
    
def executeInstruction(num: int, instruction: str) -> int:
    if num == 0 and len(instruction) == 1:
        return int(instruction)
    
    if instruction[0] == '*':
        return num * int(instruction[1:])
    
    elif instruction[0] == '/':
        return num // int(instruction[1:])
    
    elif len(instruction) == 1:
        return num * 10 + int(instruction)
    
    elif '->' in instruction:
        s = str(num)
        target = instruction[0]
        replacement = instruction[3]
        
        return int(s.replace(target, replacement))
    
    elif instruction == 'oct':
        return int(oct(num)[2:])
    
    elif instruction == 'bksp':
        if num < 10:
            return 0
        
        return num // 10
    return 0

if __name__ == '__main__':
    answer = solutionTwo(sequences)
    print(answer)
        