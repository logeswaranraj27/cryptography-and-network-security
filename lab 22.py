# Demonstration CBC with the affine modulo 256 cipher
def affine_encrypt(byte, a=5, b=7):
    if __import__("math").gcd(a, 256) != 1:
        raise ValueError("a must be odd")
    return (a * byte + b) % 256

def affine_decrypt(byte, a=5, b=7):
    inverse = pow(a, -1, 256)
    return (inverse * (byte-b)) % 256

plain = [int(x.strip()) for x in input("Enter bytes separated by commas: ").split(",")]
iv = int(input("Enter IV byte (0-255): "))

cipher = []
previous = iv
for b in plain:
    previous = affine_encrypt(b ^ previous)
    cipher.append(previous)

recovered = []
previous = iv
for c in cipher:
    recovered.append(affine_decrypt(c) ^ previous)
    previous = c

print("Cipher:", cipher)
print("Plain :", recovered)
