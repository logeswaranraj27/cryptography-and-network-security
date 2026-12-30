# Simple 4-bit educational DES-like S-box demonstration
text = input("Enter 8-character binary plaintext: ").replace(" ", "")
key = input("Enter 8-bit key: ").replace(" ", "")

if len(text) != 8 or len(key) != 8:
    print("Use exactly 8-bit text and key.")
else:
    left = text[:4]
    right = text[4:]
    for round_number in range(2):
        x = "".join("1" if right[i] == key[i] else "0" for i in range(4))
        new_left = right
        new_right = "".join("1" if left[i] != x[i] else "0" for i in range(4))
        left, right = new_left, new_right
    print("Ciphertext:", left + right)
