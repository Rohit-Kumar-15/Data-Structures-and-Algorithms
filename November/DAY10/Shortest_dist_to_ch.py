def shortestToChar(self, s: str, c: str):
    n = len(s)
    res = [0] * n

    prev = -n

    # Left to right
    for i in range(n):                       #calculate distance l to r
        if s[i] == c:
            prev = i

        res[i] = i - prev

    prev = 2 * n

    # Right to left
    for i in range(n - 1, -1, -1):           #calculate distance r to l
        if s[i] == c:
            prev = i

        dist = prev - i

        if dist < res[i]:
            res[i] = dist

    return res

"""
Time Complexity: O(n)
Space Complexity: O(n)
"""