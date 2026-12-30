message = input("Enter binary message: ").replace(" ", "")
block_size = 8

def pad1(data):
    data += "1"
    while len(data) % block_size != 0:
        data += "0"
    return data

print("Padded with 1 and zero bits:", pad1(message))
