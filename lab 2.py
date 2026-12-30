alpha = "abcdefghijklmnopqrstuvwxyz"
key = "qwertyuiopasdfghjklzxcvbnm"  # 26-letter scrambled alphabet


def encrypt(text):
    result = ""
    for ch in text:
        if ch.islower():
            idx = alpha.index(ch)
            result += key[idx]
        elif ch.isupper():
            idx = alpha.index(ch.lower())
            result += key[idx].upper()
        else:
            result += ch
    return result


def decrypt(text):
    result = ""
    for ch in text:
        if ch.islower():
            idx = key.index(ch)
            result += alpha[idx]
        elif ch.isupper():
            idx = key.index(ch.lower())
            result += alpha[idx].upper()
        else:
            result += ch
    return result


# Example Usage
msg = input("Enter message: ")
enc = encrypt(msg)
print("Encrypted:", enc)
print("Decrypted:", decrypt(enc))
