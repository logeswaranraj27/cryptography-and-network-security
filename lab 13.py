# Hill cipher known/chosen plaintext key recovery demonstration
import math

pairs = input("Enter plaintext-ciphertext pairs separated by commas: ")
pairs = [x.strip() for x in pairs.split(",")]
print("For a 2x2 Hill cipher, collect enough two-letter pairs.")

known_plain = [[0, 0], [0, 1], [1, 0], [1, 1]]
print("Example known plaintext vectors:", known_plain)
print("Solve K * P = C modulo 26, e.g. K = C * inverse(P).")
