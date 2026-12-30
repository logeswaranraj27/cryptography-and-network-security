import math

alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
text = input("Enter affine ciphertext: ").upper()

def gcd(a, b):
    return math.gcd(a, b)

freq = [(ch, text.count(ch)) for ch in set(text) if ch.isalpha()]
freq.sort(key=lambda x: x[1], reverse=True)
print("Most frequent letters:", freq[:2])

if len(freq) < 2:
    print("Need more ciphertext.")
else:
    c1 = ord(freq[0][0]) - 65
    c2 = ord(freq[1][0]) - 65
    p1, p2 = 4, 20  # E and U as likely plaintext letters
    found = False
    for a in range(26):
        if gcd(a, 26) == 1:
            ai = pow(a, -1, 26)
            b = (c1 - a * p1) % 26
            if (a * p2 + b) % 26 == c2:
                out = "".join(
                    chr((ai * (ord(ch)-65-b)) % 26 + 65)
                    if ch.isalpha() else ch
                    for ch in text
                )
                print("Possible key:", (a, b))
                print("Plaintext:", out)
                found = True
    if not found:
        print("Assumption E/U does not fit; try another pair.")
