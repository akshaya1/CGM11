s = input("Enter string: ")
n = len(s)
for i in range(1 << n):
 subset = ""
 for j in range(n):
  if i & (1 << j): subset += s[j]
 print(subset)