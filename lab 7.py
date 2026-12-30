text = input("Enter substitution ciphertext: ").upper()

# Small frequency-based initial guess. Replace the mapping as needed.
frequency = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
cipher_order = sorted(set(text), key=lambda ch: text.count(ch), reverse=True)
mapping = dict(zip(cipher_order, frequency))

print("Automatic rough guess:")
print("".join(mapping.get(ch, ch) for ch in text))
print("Cipher letters:", "".join(cipher_order))
print("Guess letters:", "".join(frequency[:len(cipher_order)]))
