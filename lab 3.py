def create_matrix(key):
    key = key.upper().replace("J", "I")
    seen = []
    for ch in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch.isalpha() and ch not in seen:
            seen.append(ch)
    return [seen[i : i + 5] for i in range(0, 25, 5)]


def find_pos(matrix, ch):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c


def prepare_text(text):
    text = "".join([c for c in text.upper().replace("J", "I") if c.isalpha()])
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 == len(text) or text[i] == text[i + 1]:
            b = "X"
            i += 1
        else:
            b = text[i + 1]
            i += 2
        pairs.append((a, b))
    return pairs


def playfair(text, key, mode="encrypt"):
    matrix = create_matrix(key)
    shift = 1 if mode == "encrypt" else -1
    result = ""

    for a, b in prepare_text(text):
        r1, c1 = find_pos(matrix, a)
        r2, c2 = find_pos(matrix, b)

        if r1 == r2:  
            result += matrix[r1][(c1 + shift) % 5] + matrix[r2][(c2 + shift) % 5]
        elif c1 == c2: 
            result += matrix[(r1 + shift) % 5][c1] + matrix[(r2 + shift) % 5][c2]
        else: 
            result += matrix[r1][c2] + matrix[r2][c1]

    return result

key = input("Enter key: ")
msg = input("Enter message: ")

enc = playfair(msg, key, "encrypt")
dec = playfair(enc, key, "decrypt")

print("Encrypted:", enc)
print("Decrypted:", dec)
