# in case of three digit
# num = int(input("Enter your number here: "))
# original = num
# cube = 0
# while(num>0):
#     digit = num%10
#     cube += digit * digit * digit 
#     num = num//10
# if(cube==original):
#     print("Armstrong")
# else:
#     print("Not a armstrong")
    
# in case of four digit
# num = int(input("Enter your number here: "))
# original = num
# four = 0
# while(num>0):
#     digit = num%10
#     four += digit * digit * digit * digit
#     num = num//10
# if(four==original):
#     print("Armstrong")
# else:
#     print("Not a armstrong")

# num = int(input("Enter your number here:"))
# while(num>0):
#     if(num%2==0 or num%3==0 or num%5==0):
#         print("prime number")
#     else:
#         print("not a prime number")

# num = int(input("Enter your number here: "))
# if(num%3==0):
#     print("Weird")
# elif(num%2==0):
#     if(2<num<5):
#         print("Not weird")
#     elif(6<num<20):
#         print("Weird")
#     elif(num>20):
#         print("Not Weird")
#     else:
#         print("Not in the range")
# else:
#     print("nothing")


# num = int(input("Enter your number here: "))
# sum = 0
# length = len(str(num))
# original = num
# while(num>0):
#     digit = num%10
#     sum += digit ** length
#     num = num//10
# if(sum == original):
#     print(original,"Armstrong")
# else:
#     print(original,"Not a armstrong")

# num = int(input("ENter your number here: "))
# rev = 0
# original = num
# while(num>0):
#     digit = num%10
#     rev = rev*10+digit
#     num = num//10
# if(rev == original):
#     print("Palindrome")
# else:
#     print("Not a palindrome")

# name = input("ENter your name first here: ")
# maths = int(input("Enter your maths number here: "))
# physics = int(input("Enter your physics number here: "))
# chemistry = int(input("Enter your chemistry number here: "))
# python = int(input("Enter your python number here: "))
# FullStack = int(input("Enter your FullStack number here: "))
# avg = (maths+physics+chemistry+python+FullStack)/5
# if(avg>=90):
#     print(f"{name} your Grade A with {avg}%")
# elif(80<avg<89):
#     print(f"{name} your Grade B with {avg}%")
# elif(70<avg<79):
#     print(f"{name} your Grade C with {avg}%")
# elif(60<avg<69):
#     print(f"{name} your Grade D with {avg}%")
# else:
#     print(f"{name} you are Fail")

# name = input("Enter your string here: ")
# vow = 0
# cons = 0
# digits = 0
# spaces = 0 
# special = 0
# i = 0
# while(i < len(name)):
#     ch = name[i]
#     if(ch in "aeiouAEIOU"):
#         vow+=1
#     elif(ch.isdigit()):
#         digits+=1
#     elif(ch in " "):
#         spaces +=1
#     elif not(ch.isalnum() and ch!=" "):
#         special+=1
#     elif(ch.isalpha()):
#         cons+=1
#     i+=1
# print(f"vowels {vow}")
# print(f"Consonants {cons}")
# print(f"Digits {digits}")
# print(f"Spaces {spaces}")
# print(f"Special Characters {special}")

# password = input("Enter your password here: ")
# has_upper = False
# has_lower = False
# has_digit = False
# has_special = False
# special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/\\`~"
# if(len(password)>=8):
#     for char in password:
#         if(char.isupper()):
#             has_upper = True
#         elif(char.islower()):
#             has_lower = True
#         elif(char.isdigit()):
#             has_digit = True
#         elif(char in special_characters):
#             has_special = True
#     if(has_upper and has_lower and has_digit and has_special):
#         print("Strong password")
#     else:
#         print("Weak Password")

# num = int(input("Enter your number here: "))
# for i in range(1,num+1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# name = input("Enter your string here: ")
# checked = ""
# for i in range(len(name)):
#     ch=name[i]
#     count = 0
#     if ch not in checked:
#         for j in range(len(name)):
#             if name[j] == ch:
#                 count+=1
#         print(f"{ch}: {count}")
#         checked += ch


# for i in range(1,6):
#     for j in range(1,6):
#         print(i,j)

# i = 0
# j = 0
# for i in range(1,5):
#     for j in range(1,i):
#         j+=i
#         print("*",end="")
#     print("*")

# for i in range(1,6):
#     print(i)
# print("Hello")

# for i in range(1,6):
#     for j in range(1,i):
#         j+=1
#         print(j,end="")
#     print(i)