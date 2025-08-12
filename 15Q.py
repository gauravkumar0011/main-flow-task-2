def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count

# Input
s = input()
print(string_length(s))
