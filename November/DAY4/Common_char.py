def commonChars(self, words: list[str]) -> list[str]:
    common = [0]*26

    for ch in words[0]:
        index = ord(ch) - ord('a')
        common[index] += 1
    
    for i in range(1, len(words)):
        freq = [0]*26
        for ch in words[i]:
            index = ord(ch) - ord('a')
            freq[index] += 1
        
        for j in range(26):
            if freq[j] < common[j]:
                common[j] = freq[j]
    res = []
    for i in range(26):
        while common[i] > 0:
            res.append(chr(i+ord('a')))
            common[i] -= 1
    return res

"""
Time Complexity: O(nxk +26n)
Space Complexity: O(26+r)
"""