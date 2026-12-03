n = int(input("Enter an integer: "))
number = abs(n)
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10
if n < 0:
    reverse = -reverse
print("Reverse =", reverse)
