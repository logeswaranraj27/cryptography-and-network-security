plain = "send more money"
key = [9, 0, 1, 7, 23, 15, 21, 14, 11, 11, 2, 8, 9]

letters = [c for c in plain if c.isalpha()]
cipher = []
for i, ch in enumerate(letters):
    cipher.append(chr((ord(ch)-97 + key[i]) % 26 + 97))
print("Ciphertext:", "".join(cipher))

target = "cash not needed"
target_letters = [c for c in target if c.isalpha()]
found_key = [(ord(c)-97 - (ord(p)-97)) % 26
             for p, c in zip(letters, target_letters)]
print("Required key for 'cash not needed':", found_key)
