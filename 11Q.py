import math

def lcm_and_gcd(a, b):
    gcd_val = math.gcd(a, b)
    lcm_val = abs(a * b) // gcd_val
    return lcm_val, gcd_val

# Input
a, b = map(int, input().split())
lcm_val, gcd_val = lcm_and_gcd(a, b)
print(lcm_val, gcd_val)
