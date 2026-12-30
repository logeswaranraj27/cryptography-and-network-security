key = int(input("Enter 28-bit DES key in decimal: "), 10)
left = (key >> 14) & ((1 << 14)-1)
right = key & ((1 << 14)-1)

print("First 24-bit source subset:", left)
print("Second 24-bit source subset:", right)
print("In real DES, each subkey combines selected bits from")
print("the left and right 28-bit halves.")
