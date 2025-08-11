# num = int(input("Enter your number here: "))
# if(num%2==0):
#     print("The number is even")
# else:
#     print("The number is odd")

# num = int(input("Enter your number here: "))
# if(num>0):
#     print("The number is positive")
# elif(num==0):
#     print("The number is equal to zero")
# else:
#     print("The number is negative")

# age = int(input("Enter your age here: "))
# if(age>18):
#     vote = input("(Enter yes or no)DO you have your id card: ")
#     if(vote=="yes"):
#         print("You are elligible")
#     else:
#         print("You are not allow without id card")
# else:
#     print("Your age is too small for vote")

# num1 = int(input("Enter your first number here: "))
# num2 = int(input("Enter your second number here: "))
# num3 = int(input("Enter your third number here: "))
# if(num1 > num2 and num1 > num3):
#     print("The num1 is greater")
# elif(num2 >num3):
#     print("The num2 is greater")
# else:
#     print("The num3 is greater")

# num1 = int(input("Enter your first number here: "))
# num2 = int(input("Enter your second number here: "))
# num3 = int(input("Enter your third number here: "))
# if(num1 > num2):
#     if(num1 > num3):
#         print("The num1 is greater")
#     else:
#         print("The num1 is smaller than num2 and num3")
# elif(num2>num3):
#     print("The num2 is greater")
# else:
#     print("The num3 is greater")

# year = int(input("Enter your year here: "))
# if((year%4==0) and (year%100!=0) or (year%400==0)):
#     print("The year is a leap year")
# else:
#     print("The year is not a leap year")

# password = input("Enter your password here: ")
# twicePassword = input("Enter your confirm password here: ")
# if((password == twicePassword)):
#     if(len(password)>8):
#         print("The password set")
#     else:
#         print("The password not accepted entered password in a acceptable range")
# else:
#     print("The password doesn't match")

# marks=int(input("Enter your marks in range of 0 to 100 here: "))
# if(0<=marks<=100):
#     if(marks >= 90):
#         print("Your grade is A Welldone")
#     elif((marks>80) and (marks<=89)):
#         print("Your grade is B")
#     elif((marks>70) and (marks<=79)):
#         print("Your grade is C")
#     elif((marks>60) and (marks<=69)):
#         print("Your grade is D")
#     else:
#         print("Your grade is F")
# else:
#     print("Enter the number in the given range")

# char = input("Enter your character here: ")
# if(len(char)!=1):
#     print("please enter only one character")
# elif(char.isalpha()):
#     if(char.lower() in "aeiou"):
#         print("It's a vowel")
#     else:
#         print("Its a consonant")
# elif(char.isdigit()):
#     print("It's a digit")
# else:
#     print("It's a special character")

# num = int(input("Enter your number here: "))
# if((num//2)*2==num):
#     print("Even")
# else:
#     print("Odd")

# num = int(input("Enter your number here: "))
# message = "Even" if(num%2==0) else "Odd"
# print(message)

# num = range(1,10)
# print(5 in num)

# str = input("Enter your string here: ")
# print(str[0:3])
# print(str[-3:])
# print(str[::-1])
# print(str[::2])

# sentence = input("Enter your sentence here: ")
# print(sentence.upper())
# print(sentence.lower())
# print(sentence.replace(" ",("_")))
# print(sentence.split())
# print(sentence.count("the"))

# str = input("enter your string here: ")
# print(str.isdigit())
# print(str.isalpha())
# print(str.isalnum())
# print(str.isspace())
# print(str.istitle())

# str = float(input("Enter your number: "))
# print(round(str,2))
# print(abs(str))
# print(int(str))
# print(f"{str * 100:.2f}")

# name = input("Enter your full name here: ")
# parts = name.split()
# initials = ""
# for part in parts:
#     if part:  # avoid empty
#         initials += part[0].upper() + "."
# print("Initials:", initials)
# alpha = name.replace(" ","").isalpha()
# print(alpha)
# if((name == "a") or (name == "e") or (name == "i") or (name == "o") or (name=="u")):
#     print("yes vowels here")
# else:
#     print("no the vowels are not here")

# num = int(input("Enter your first number here: "))
# operators = input("Enter your operators here(+,*,>,<): ")
# num2 = int(input("Enter your second number here: "))
# if(operators == "+"):
#     print(f"The sum of {num} and {num2} is {num + num2}")
# elif(operators == "*"):
#     print(f"The multiplication of {num} and {num2} is {num * num2}")
# else:
#     print("Nothing")

# name= input("Enter your name here: ")
# print("Last letter:", name[-1])
# print("Ends with vowel?", name[-1].lower() in 'aeiou')

# num_str = input("Enter a decimal number: ")
# num = float(num_str)
# print("Double:", num * 2)


# num = int(input("Enter your number here: "))
# if((num%3==0) and (num%5==0)):
#     print("FizzBuzz")
# elif((num%3==0)):
#     print("Fizz")
# elif((num%5==0)):
#     print("Buzz")
# else:
#     print("not divisible by 3 and 5 both")

# name = input("Enter your full name here: ")
# word = name.split()
# if(word[-1] in "Singh singh Kaur kaur"):
#     print("Likely form punjab")
# else:
#     print("Region Unknown")

num1 = int(input("Enter your first number here: "))
num2 = int(input("Enter your second number here: "))