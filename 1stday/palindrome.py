num = (int(input("Enter your number here: ")))
choice = input("you want to include signs in palindrome number type yes or no: ")
original = (num)
rev = 0
if(choice == "yes"):
    while (num > 0):
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10
    if(original == rev):
        print(f"Yes it is a Palindrome number : {original}")
    else:
        print(f"No it's Not a palindrome number : {original}")
elif(choice == "no"):
    num1 = abs(num)
    while (num1 > 0):
        digit = num1 % 10
        rev = rev * 10 + digit
        num1 = num1 // 10
    if(original == rev):
        print(f"Yes it is a Palindrome number (Palindrome ignores sign): {original}")
    else:
        print(f"No it's Not a palindrome number (Palindrome ignores sign): {original}")
else:
    print("Enter only (yes or no) in lowercase")