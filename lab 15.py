text = input("Enter additive-cipher ciphertext: ").upper()
limit = int(input("How many candidates: "))
common = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

def english_score(s):
    total = sum(s.count(ch) for ch in common)
    e_bonus = s.count("E") * 3
    return total + e_bonus

candidates = []
for shift in range(26):
    plain = "".join(
        chr((ord(ch)-65-shift) % 26 + 65) if ch.isalpha() else ch
        for ch in text
    )
    candidates.append((english_score(plain), shift, plain))

for score, shift, plain in sorted(candidates, reverse=True)[:limit]:
    print("Shift", shift, ":", plain)
