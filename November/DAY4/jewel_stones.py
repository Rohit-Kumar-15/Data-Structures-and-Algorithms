def numJewelsInStones(self, jewels: str, stones: str) -> int:
    jewel = set()

    for j in jewels:
        if j not in jewel:
            jewel.add(j)
    
    count = 0
    for s in stones:
        if s in jewel:
            count += 1
    
    return count

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""