text = input("Enter monoalphabetic ciphertext: ").upper()
limit = int(input("How many candidates: "))
freq = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
cipher_letters = sorted(set(ch for ch in text if ch.isalpha()),
                        key=lambda ch: text.count(ch), reverse=True)
mapping = dict(zip(cipher_letters, freq))

print("Top rough candidate:")
for i in range(min(limit, 1)):
    print("".join(mapping.get(ch, ch) for ch in text))
print("Note: Use guessed words to improve mapping.")
