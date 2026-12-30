block = int(input("Enter X block: "))
key = int(input("Enter simple block key: "))

def block_encrypt(x):
    return (x ^ key) % 256

t = block_encrypt(block)
t2 = block_encrypt(block ^ t)
print("CBC MAC for X:", t)
print("CBC MAC for X || (X XOR T):", t2)
