import math

a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))

print("Valid values of b:", "all integers")
print("Valid values of a: ")
print([x for x in range(26) if math.gcd(x, 26) == 1])

def encrypt(p):
    return (a * p + b) % 26

if math.gcd(a, 26) == 1:
    a_inverse = pow(a, -1, 26)
    def decrypt(c):
        return (a_inverse * (c - b)) % 26
    print("Affine cipher example:")
    print("p=7 -> c=", encrypt(7))
    print("c=... -> p=", decrypt(encrypt(7)))
else:
    print("a is not valid because gcd(a, 26) is not 1.")
