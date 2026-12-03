a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))
if b != 0:
    quotient = a // b
    remainder = a - (quotient * b)
    print("Remainder =", remainder)
else:
    print("Divisor cannot be zero.")
