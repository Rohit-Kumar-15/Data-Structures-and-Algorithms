def capitalizeTitle(self, title: str) -> str:
    words = title.split()
    res = []

    for word in words:
        word = word.lower()

        if len(word) < 3:
            res.append(word)
        else:
            new = chr(ord(word[0]) - 32)
            for i in range(1, len(word)):
                new += word[i]

            res.append(new)

    return " ".join(res)

"""
Time Complexity: O(n^2)
Space Complexity: O(n)
"""