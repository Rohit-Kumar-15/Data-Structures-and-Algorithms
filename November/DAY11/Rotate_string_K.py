def rotateString(s, k):
    rot = s+s
    n = len(s)
    arr = []

    for i in range(k, n+k):
        arr.append(rot[i])
    return "".join(arr)