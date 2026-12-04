import json

with open("sequence.json", "r") as f:
    sequence = json.load(f)
    
def solutionMinInstructions(sequence: list[str]) -> int:
    answer = 0
    
    for barcode in sequence:
        answer += printBarcode(barcode)
        
    return answer

def solutionMinInstructinonsOneBigBarcode(sequence: list[str]) -> int:
    barcode = "".join(sequence)
    return printBarcode(barcode)
    
    
def printBarcode(barcode: str) -> int:
    n = len(barcode)
    for i in range(1, n + 1):
        seq: list[None | str] = [None] * n
        solutionFlag = True
        
        for j, c in enumerate(barcode):
            if c == "?":
                continue
            
            idx = j % i
            if seq[idx] is not None and seq[idx] != c:
                solutionFlag = False
                break
            
            seq[idx] = c
            
        if solutionFlag:
            return i
    
    return 1

def testPrintBarcode():
    seq = "o??v???y"
    assert printBarcode(seq) == 5, f"Expected 5 got {printBarcode(seq)}"
    
    seq2 = "??bg?v??"
    assert printBarcode(seq2) == 4, f"Expected 4 got {printBarcode(seq2)}"
    
    seq3 = "??b?????"
    assert printBarcode(seq3) == 1, f"Expected 1 got {printBarcode(seq3)}"
    
    seq4 = "???"
    assert printBarcode(seq4) == 1, f"Expected 1 got {printBarcode(seq4)}"
    
    seq5 = "?rv"
    assert printBarcode(seq5) == 2, f"Expected 2 got {printBarcode(seq5)}"
    
    seq6 = "abc?deabcdpoy"
    assert printBarcode(seq6) == 13, f"Expected 13 got {printBarcode(seq6)}"
    
if __name__ == "__main__":
    answer = solutionMinInstructinonsOneBigBarcode(sequence)
    print(answer)
    
            
            
            