def reverseWords(self, s: str) -> str:
    words = s.split()
    res = []
    for word in words:
        ch = list(word)
        l = 0
        r = len(ch)-1
        while l<r:
            ch[l], ch[r] = ch[r], ch[l]
            l += 1
            r-= 1
        res.append ("".join(ch))
    return " ".join(res)

"""
Time Complexity: O(n)
Space Complexity: O(n)
"""