import string


def caesar(text, k):
    alpha = string.ascii_lowercase
    shifted = alpha[k:] + alpha[:k]
    table = str.maketrans(alpha + alpha.upper(), shifted + shifted.upper())
    return text.translate(table)


# Example
msg = input("Message: ")
k = int(input("Shift (1-25): "))

enc = caesar(msg, k)
print("Encrypted:", enc)
print("Decrypted:", caesar(enc, -k))
