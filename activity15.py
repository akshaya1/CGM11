n = int(input("Enter number: "))
bits = int(input("Total bits: "))
mask = (1 << bits) - 1
print("Flipped bits:", n ^ mask)