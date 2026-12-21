def compress(self, chars):
    n = len(chars)
    read = 0
    write = 0

    while read < n:
        count = 0
        current = chars[read]

        # Count consecutive occurrences
        while read < n and chars[read] == current:
            count += 1
            read += 1

        # Write the character
        chars[write] = current
        write += 1

        # Write the count if greater than 1
        if count > 1:
            digits = str(count)

            for digit in digits:
                chars[write] = digit
                write += 1

    return write