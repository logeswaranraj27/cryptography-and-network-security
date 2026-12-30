message = input("Enter a binary message: ").replace(" ", "")
block_size = int(input("Enter block size: "))

padded = message
if len(padded) % block_size != 0:
    padded += "1"
    while len(padded) % block_size != 0:
        padded += "0"
else:
    padded += "1"
    while len(padded) % block_size != 0:
        padded += "0"

print("Padded message:", padded)
print("An extra padding block makes message boundaries unambiguous.")
