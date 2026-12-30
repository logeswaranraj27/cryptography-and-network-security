plain = input("Enter plaintext: ").lower()
key = input("Enter key numbers separated by spaces: ")
key = [int(x) for x in key.split()]

cipher = []
j = 0
for ch in plain:
    if ch.isalpha():
        c = chr((ord(ch)-97 + key[j % len(key)]) % 26 + 97)
        cipher.append(c)
        j += 1
    else:
        cipher.append(ch)
print("Ciphertext:", "".join(cipher))
