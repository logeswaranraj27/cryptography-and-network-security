block_size = int(input("Enter block size (64 or 128): "))
constants = {64: "0x1B", 128: "0x87"}
if block_size not in constants:
    print("Only 64 and 128 are supported.")
else:
    print("CMAC constant:", constants[block_size])
print("Left shift moves each bit one position left.")
print("If an overflow bit occurs, XOR with the constant;")
print("otherwise derive the next subkey directly.")
