num = int(input("Enter your number here: "))
rev = 0
is_negative = num < 0
num = abs(num)
while (num > 0):
    digit = (num % 10)
    rev = rev * 10 + digit
    num = num // 10
if (is_negative):
    rev = -rev
print(f"Your number is reversed: {rev}")