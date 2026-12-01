import json
import heapq

with open('ids.json', 'r') as f:
    data = json.load(f)

def solutionMostCommon(data: list[int]) -> int:
    frequency = {}
    
    for i in data:
        i = int(i)
        frequency[i] = frequency.get(i, 0) + 1
            
    heap = []
    for num, freq in frequency.items():
        if len(heap) < 3:
            heapq.heappush(heap, (freq, num))
        elif freq > heap[0][0]:
            heapq.heappushpop(heap, (freq, num))
            
    res = 1
    for freq, num in heap:
        res *= num
    return res

def solutionLeastCommon(data: list[int]) -> int:
    frequency = {}
    
    for i in data:
        i = int(i)
        frequency[i] = frequency.get(i, 0) + 1
            
    heap = []
    for num, freq in frequency.items():
        if len(heap) < 3:
            heapq.heappush(heap, (-freq, num))
        elif freq < -heap[0][0]:
            heapq.heappushpop(heap, (-freq, num))
            
    res = 1
    for freq, num in heap:
        res *= num
    return res
    
if __name__ == '__main__':
    answer = solutionLeastCommon(data)
    print(answer)
        