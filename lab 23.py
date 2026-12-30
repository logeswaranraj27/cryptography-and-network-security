plain = [int(x.strip()) for x in input("Enter bytes separated by commas: ").split(",")]

def encrypt(byte, counter):
    return byte ^ ((3 * counter + 17) % 256)

cipher = [encrypt(b, i) for i, b in enumerate(plain)]
recovered = [encrypt(c, i) for i, c in enumerate(cipher)]
print("Cipher:", cipher)
print("Decrypted:", recovered)
