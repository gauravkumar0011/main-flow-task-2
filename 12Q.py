def reverse_list(lst):
    start = 0
    end = len(lst) - 1
    while start < end:
        lst[start], lst[end] = lst[end], lst[start]  # Swap
        start += 1
        end -= 1
    return lst

# Input
lst = list(map(int, input().split()))
print(reverse_list(lst))
