p = int(input("Enter public prime p: "))
g = int(input("Enter public base g: "))
a = int(input("Alice secret x: "))
b = int(input("Bob secret y: "))

A = pow(g, a, p)
B = pow(g, b, p)
alice_key = pow(B, a, p)
bob_key = pow(A, b, p)

print("Alice sends:", A)
print("Bob sends:", B)
print("Shared key:", alice_key)
print("Bob result:", bob_key)
