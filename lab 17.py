key = int(input("Enter 28-bit key in decimal: "))
shifts = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

def rotate_left_28(value, n):
    mask = (1 << 28) - 1
    value &= mask
    return ((value << n) | (value >> (28-n))) & mask

schedule = []
current = key & ((1 << 28)-1)
for n in shifts:
    schedule.append(current)
    current = rotate_left_28(current, n)
print("Encryption subkey schedule:", schedule)
print("Decryption subkey schedule:", list(reversed(schedule)))
