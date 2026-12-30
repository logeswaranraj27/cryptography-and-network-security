n = int(input("Enter n: "))
e = int(input("Enter public exponent e: "))

factors = []
for p in range(2, int(n**0.5)+1):
    if n % p == 0:
        factors = [p, n//p]
        break

if len(factors) != 2:
    print("Factors not found.")
else:
    p, q = factors
    phi = (p-1)*(q-1)
    d = pow(e, -1, phi)
    print("p =", p, "q =", q)
    print("phi(n) =", phi)
    print("Private exponent d =", d)
