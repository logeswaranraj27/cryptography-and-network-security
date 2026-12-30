def vigenere(text, key, mode="encrypt"):
    result = ""
    key = key.upper()
    k_idx = 0

    for ch in text:
        if ch.isalpha():
            shift = ord(key[k_idx % len(key)]) - ord("A")
            if mode == "decrypt":
                shift = -shift

            start = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - start + shift) % 26 + start)
            k_idx += 1
        else:
            result += ch

    return result


msg = input("Enter message: ")
key = input("Enter key: ")

enc = vigenere(msg, key, "encrypt")
dec = vigenere(enc, key, "decrypt")

print("Encrypted:", enc)
print("Decrypted:", dec)
