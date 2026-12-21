def findAndReplacePattern(self, words: list[str], pattern: str) -> list[str]:
    res = []
    for word in words:
        map1 = {}
        map2 = {}
        valid = True

        for i in range(len(pattern)):
            a = word[i]
            b = pattern[i]

            if a in map1:
                if map1[a] != b:
                    valid = False
            else:
                map1[a] = b
            
            if b in map2:
                if map2[b] != a:
                    valid = False
            else:
                map2[b] = a
        if valid:
            res.append(word)
    return res