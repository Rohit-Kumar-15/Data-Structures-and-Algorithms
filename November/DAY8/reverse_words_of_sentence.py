def reverseWords(self, s: str) -> str:
    res = ""
    words = s.split()
    for i in range(len(words)-1, -1, -1):
        res += words[i]+ " " if i > 0 else words[i]
    return res