def reversePrefix(self, word: str, ch: str) -> str:
    arr = list(word)
    r = -1

    for i in range(len(arr)):
        if arr[i] == ch:
            r = i
            break

    if r == -1:
        return word

    l = 0

    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        l += 1
        r -= 1
    return "".join(arr)

"""
Time Complexity: O(n)
Space Complexity: O(n)
"""