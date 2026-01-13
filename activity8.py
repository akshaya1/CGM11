arr = [1, 2, 3, 2, 1, 4]
xor = 0
for x in arr:
 xor ^= x
setbit = xor & -xor
x = y = 0
for num in arr:
 if num & setbit:
  x ^= num
 else:
  y ^= num
print("Two occurring numbers:", x, y)