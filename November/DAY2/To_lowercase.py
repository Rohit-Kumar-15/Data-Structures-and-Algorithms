def toLowerCase(self, s: str) -> str:
    res = ""

    for ch in s:
        if ch >= 'A' and ch <= 'Z':
            res += chr(ord(ch)+32)
        else:
            res += ch
    return res

"""
Time Complexity: O(n)
Space Complexity: O(n)
"""