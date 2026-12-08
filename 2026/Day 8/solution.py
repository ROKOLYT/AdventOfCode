import json
import math

with open('data.json', 'r') as f:
    data = json.load(f)
    
def solutionPass(data: dict[str, str | int]) -> str:
    
    def extendPassword(password: str, i: int) -> str:
        if 2 * i > len(password):
            raise KeyError
        
        appendix = list(password[i:2*i + 1])
        appendix.reverse()
        appendix = ''.join(appendix)
        
        return password + appendix
    
    password = data['Seed']
    start = data['password_start']
    length = data['password_length']
        
    i = 0
    while len(password) < start + length:
        password = extendPassword(password, i)
        i += 1
    return password[start - 1:start + length - 1]

def solutionPassBig(data: dict[str, str | int]) -> str:
    
    def get_char(p: int, seed: str) -> str:
        seed_len = len(seed)
        while p > seed_len:
            d = p - seed_len
            n = (math.isqrt(1 + 8 * d) - 1) // 2
            if n * (n + 1) // 2 < d:
                n += 1
            prev_len = seed_len + (n - 1) * n // 2
            k = p - prev_len
            p = 2 * n - k
        return seed[p - 1]
    
    seed = data['Seed']
    start = data['password_start'] + 100000000000000
    length = data['password_length']
    
    answer = ""
    for idx in range(start, start + length):
        answer += get_char(idx, seed)
        
    return answer


    
if __name__ == '__main__':
    answer = solutionPassBig(data)
    print(answer)