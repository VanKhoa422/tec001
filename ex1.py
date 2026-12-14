# Cafe order calculator
cus_class = 3
second_price = 45000
total = cus_class * second_price
print('Total: ' , total)
discount = int(input('Discount (%): '))
final = total - total * discount / 100
print('Final price:', final)