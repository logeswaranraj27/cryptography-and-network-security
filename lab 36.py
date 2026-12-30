import math

print("Valid a values:", [a for a in range(26) if math.gcd(a, 26) == 1])
print("b has no restriction; it can be any value from 0 to 25.")
