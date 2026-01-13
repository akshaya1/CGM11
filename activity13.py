dividend = int(input("Dividend: "))
divisor = int(input("Divisor: "))
count = 0
temp = dividend
while temp >= divisor:
 temp -= divisor
 count += 1
print("Quotient:", count)