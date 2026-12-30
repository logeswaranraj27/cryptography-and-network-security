import math

# Each of 25 letters can appear once. The first position has 25 choices,
# then 24, and so on, so all arrangements are 25!.
number_of_keys = math.factorial(25)
print("Possible Playfair matrices:", number_of_keys)
print("Approximate power of 2: 2^", round(number_of_keys.bit_length() - 1))
print("Effectively unique keys are fewer because equivalent rotations,")
print("row/column transformations and duplicate matrices exist.")
