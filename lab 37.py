text = input("Enter ciphertext: ").upper()
limit = int(input("How many rough candidates: "))
cipher_letters = sorted(set(ch for ch in text if ch.isalpha()),
                        key=lambda ch: text.count(ch), reverse=True)
freq = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
mapping = dict(zip(cipher_letters, freq))

print("Rough candidates:")
for i in range(limit):
    print(i+1, "".join(mapping.get(ch, ch) for ch in text))
