import math

n = int(input("Enter n: "))
block = int(input("Enter a plaintext block (number): "))
factor = math.gcd(block, n)
print("gcd(block, n) =", factor)
if factor == 1:
    print("No factor exposed.")
elif factor == n:
    print("The block is a multiple of n.")
else:
    print("Factor n by this value:", factor)
