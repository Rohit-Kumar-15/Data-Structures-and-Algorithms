def checkIfPangram(self, sentence: str) -> bool:
    present = [0]*26
    for ch in sentence:
        index = ord(ch)-ord('a')
        present[index] = 1
    for i in range(26):
        if present[i] == 0:
            return False
    return True