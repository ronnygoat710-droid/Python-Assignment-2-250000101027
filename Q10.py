number = int(input("Enter a two-digit number: "))
number = abs(number)
tens = number // 10
ones = number % 10
print("Sum of digits =", tens + ones)
