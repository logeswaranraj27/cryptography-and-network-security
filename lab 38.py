plain = input("Enter known plaintext (letters only): ").upper()
cipher = input("Enter known ciphertext (letters only): ").upper()

if len(plain) != len(cipher) or len(plain) < 4:
    print("Need at least four matching letters.")
else:
    pairs = [(ord(plain[i])-65, ord(cipher[i])-65)
             for i in range(len(plain))]
    print("Use matching pairs:", pairs)
    print("For 2x2 Hill cipher, solve K*P=C modulo 26.")
