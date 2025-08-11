# name = input("ENter your string here: ")
# vow = 0
# for char in name:
#     if(char in "aeiouAEIOU"):
#         vow += 1
# print(name.upper())
# print(vow)

# name = input("ENter your string here: ")
# list = name.split()
# if((list[0] == "Hello") and (list[-1] == "World")):
#     print("yes")
# else:
#     print("no")

# name = "            hello world         "
# print(name)
# print(name.strip())

# name = input("Enter your string here: ")
# print(name.replace("a","@"))

# a = int(input("ENter your first number here: "))
# b = int(input("ENter your second number here: "))
# c = int(input("ENter your third number here: "))
# if((a>b) and (a>c)):
#     print("first number is greater")
# elif(b>c):
#     print("second number is greater")
# else:
#     print("third number is greater")

# a = int(input("Enter your first number here: "))
# b = int(input("Enter your second number here: "))
# a = a+b
# b = a-b
# a=a-b
# print("After swapping")
# print("a - first number = ",a)
# print("b - second number = ",b)

# num = int(input("Enter your number here: "))
# if((num%3==0) and (num%5==0)):
#     print("yes divisible")
# else:
#     print("no it's not divisible")

# n = int(input("Enter a number: "))
# print(n % 3 == 0 and n % 5 == 0)

# a = int(input("ENter your first number here: "))
# b = int(input("ENter your second number here: "))
# c = int(input("ENter your third number here: "))
# if(((a+b+c)/3 > 50) and (a!=0) and (b!=0) and (c!=0)):
#     print("pass")
# else:
#     print("fail")

# hindi = int(input("ENter your hindi subjects marks here: "))
# english = int(input("ENter your english subjects marks here: "))
# maths = int(input("ENter your maths subjects marks here: "))
# chemistry = int(input("ENter your chemistry subjects marks here: "))
# physics = int(input("ENter your hindi physics marks here: "))
# percentage = (hindi + english + maths + chemistry + physics)/5
# print(percentage)

# num = int(input("ENter your number here: "))
# if(num%2==0):
#     print("Even")
# else:
#     print("Odd")

# num = int(input("Enter your number here: "))
# if(num>0):
#     print("number is positive")
# elif(num==0):
#     print("Number is equal to zero")
# elif(num<0):
#     print("NUmber is negative")
# else:
#     print("Please enter a valid number")

# age = int(input("Enter your age here: "))
# if(age<18):
#     print("Minor")
# else:
#     print("Adult")

# name = input("ENter your string here: ")
# vowels = 0
# consonent =0
# for char in name:
#     if(char in"aeiouAEIOU"):
#         vowels+=1
#     else:
#         consonent+=1
# print(vowels)
# print(consonent)

# num = int(input("Enter your number here: "))
# if(num%4==0):
#     print("leap year")
# else:
#     print("normal year")

# num = int(input("Enter your marks here: "))
# if(num>90):
#     print("A")
# elif((num>75)and(num<89)):
#     print("B")
# elif((num>50)and(num<75)):
#     print("C")
# else:
#     print("Fail")

# num = int(input("ENter your number here: "))
# if(num%2==0):
#     if(num%4==0):
#         print("yes")
#     else:
#         print("no")

# num1 = int(input("ENter your first number here: "))
# num2 = int(input("ENter your second number here: "))
# if((num1%2==0) and (num2%2==0)):
#     print(num1 + num2)
# else:
#     print(num1 * num2)

# user = input("Enter your username here: ")
# password = input("Enter your password here: ")
# if((len(user)>5) and (len(password)>5)):
#     print("Login Success")
# else:
#     print("Failed")

# character = input("ENter your character here: ")
# if(character.isalpha()):
#     print("Character is alphabet")
# elif(character.isdigit()):
#     print("Character is digit")
# else:
#     print("Character is special")


# for i in range(0,51):
#     if(i%2==0):
#         print(i)
#     i+=1

# num = int(input("ENter your number here: "))
# fact = 1
# for i in range(1,num+1):
#     fact *= i
# print(fact)

# name = input("Enter your string here: ")
# rev = ""
# for char in name:
#     rev = char + rev
# print(rev)

# num = int(input("ENter your number here: "))
# for i in range(1,11):
#     print(f"2 X {i} = {num*i}")
#     i+=1


# sum = 0
# for i in range(1,101):
#     if(i%3==0):
#         sum += i
# print(sum)

# num = int(input("Enter your number here: "))
# rev = 0
# while(num>0):
#     digit = num%10
#     rev = rev*10+digit
#     num = num//10
# print(rev)

# num = int(input("Enter your number here: "))
# count = 0
# while(num>0):
#     digit = num%10
#     count = count + 1
#     num = num//10
# print(count)

# num = int(input("ENter your number here: "))
# palindrome = 0
# original = num
# while(num>0):
#     digit = num%10
#     palindrome = palindrome*10+digit
#     num = num//10
# if(palindrome == original):
#     print(f"Yes {original} is a palindrome number")
# else:
#     print(f"No {original} is not a palindrome number.")
# print(palindrome)

# s = "programming"
# for ch in s:
#     if s.count(ch) > 1:
#         print(ch)

# s = "world"
# i = 0
# while i < len(s):
#     print(s[i])
#     i += 1


# s = "python"
# for i in range(len(s)):
#     print(f"Index {i} = {s[i]}")

# num = int(input("Enter your number here: "))
# rev = 0
# while(num>0):
#     digit = num % 10
#     rev = rev*10+digit
#     num=num//10
# print(rev)

# num = int(input("Enter a number here: "))
# palindrome = 0
# original = num
# while(num>0):
#     digit=num%10
#     palindrome = palindrome *10+digit
#     num=num//10
# if(palindrome==original):
#     print(f"yes {original} is palindrome")
# else:
#     print(f"no {original} is not a palindrome")

# num = int(input("Enter your number here: "))
# a = 0
# b = 0
# temp = 0
# for i in range(num):
#     print(a,end=" ")
#     a,b=b,a+b

# num = int(input("Enter your number here: "))
# count = 0
# sqr =1
# while(num>0):
#     digit = num % 10
#     # count = count + 1
#     sqr += digit * digit 
#     num = num//10
#     num = sqr
# if(num==1):
#     print("It is a happy number")
# n = int(input("Enter a number: "))
# seen = []

# while n != 1:
#     if n in seen:
#         print("Not a happy number")
#         break
#     seen.append(n)

#     sum_of_squares = 0
#     while n > 0:
#         digit = n % 10
#         sum_of_squares += digit * digit
#         n = n // 10

#     n = sum_of_squares

# if n == 1:
#     print("It is a happy number")

# num = int(input("Enter a number here: "))
# original = num
# power = 1
# exponent = 0  # To track how many times we multiply by 2

# while power < num:
#     power = power * 2
#     exponent += 1

# if power == num:
#     print(f"{original} is 2 raised to the power {exponent} (2^{exponent} = {original})")
# else:
#     print(f"{original} is NOT a power of 2")


num = int(input("Enter your number here: "))
original = num
cube = 0
while(num>0):
    digit = num%10
    cube += digit * digit * digit
    num = num//10
if(cube==original):
    print("Armstrong")
else:
    print("Not a armstrong")