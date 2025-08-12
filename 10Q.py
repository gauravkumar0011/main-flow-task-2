def sum_of_digits(n):
    total = 0
    for digit in str(abs(n)):  # abs() to handle negative numbers
        total += int(digit)
    return total

# Input
n = int(input())
print(sum_of_digits(n))
