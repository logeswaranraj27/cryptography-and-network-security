alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
keyword = input("Enter keyword: ").upper()

seen = []
for ch in keyword + alpha:
    if ch.isalpha() and ch not in seen:
        seen.append(ch)
cipher = "".join(seen)
table = str.maketrans(alpha + alpha.lower(),
                      cipher + cipher.lower())
reverse = str.maketrans(cipher + cipher.lower(),
                        alpha + alpha.lower())

text = input("Enter text: ")
encrypted = text.translate(table)
print("Cipher alphabet:", cipher)
print("Encrypted:", encrypted)
print("Decrypted:", encrypted.translate(reverse))
