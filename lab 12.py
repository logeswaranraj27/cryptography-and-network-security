import math

key = [[9, 4], [5, 7]]
text = input("Enter even-length plaintext: ").upper().replace(" ", "")
text = text.replace("J", "I")
if len(text) % 2:
    text += "X"

def multiply(v):
    return [(key[r][0] * v[0] + key[r][1] * v[1]) % 26
            for r in range(2)]

cipher = []
for i in range(0, len(text), 2):
    cipher.extend(multiply([ord(text[i])-65, ord(text[i+1])-65]))

print("Cipher:", "".join(chr(n+65) for n in cipher))

det = (key[0][0] * key[1][1] - key[0][1] * key[1][0]) % 26
if math.gcd(det, 26) != 1:
    print("Key is not invertible.")
else:
    inv = pow(det, -1, 26)
    inverse = [
        [key[1][1] * inv % 26, -key[0][1] * inv % 26],
        [-key[1][0] * inv % 26, key[0][0] * inv % 26]
    ]
    plain = []
    for i in range(0, len(cipher), 2):
        v = cipher[i:i+2]
        plain.extend([(inverse[r][0]*v[0] + inverse[r][1]*v[1]) % 26
                      for r in range(2)])
    print("Decrypted:", "".join(chr(n+65) for n in plain))
