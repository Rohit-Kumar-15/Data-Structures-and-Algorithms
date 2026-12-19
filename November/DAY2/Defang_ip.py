def defangIPaddr(self, address: str) -> str:
    res = ""
    
    for ch in address:
        if ch == ".":
            res += "[.]"
        else:
            res += ch
    return res

"""
Time Complexity: O(n)
Space Complexity: O(n)
"""