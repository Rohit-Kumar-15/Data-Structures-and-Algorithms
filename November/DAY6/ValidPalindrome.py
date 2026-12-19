def validPalindrome(self, s: str) -> bool:
    def checkPalindrome(l,r):
        while l<r:
            if s[l] != s[r]:
                return False
        return True
    
    l = 0
    r = len(s)-1
    while l<r:
        if s[l]!=s[r]:
            return checkPalindrome(l+1,r) or checkPalindrome(l,r-1)
        l += 1
        r -= 1
    return True

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""