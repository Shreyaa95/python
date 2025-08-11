# str = "          python learn                "
# print(str[0:5:2])
# print(str[::-1])
# print(str.upper())
# print(str.lower())
# print(str.capitalize())
# print(str.title())
# print(str.strip())
# print(str.rstrip())
# print(str.find("p"))
# print(str.find("eg"))
# print(str.replace("a","g"))
# print(str.split())
# list=["ssssssssss","yes","hanji"]
# combine=" ".join(list)
# print(combine)

# str="PYTHONLANGUAGE"
# print(str.isupper())
# print(str.startswith("P"))
# print(str.endswith("E"))
# str2="          "
# print(str2.isspace())

# a = 3.12345
# print(round(3.12345))
# b=-5
# print(abs(b))
# print(pow(2,4))
# print(divmod(9,2))
# print(int(a))
# a=10
# b=10
# print(a is b)
# a=[1,2]
# b=a
# c=[1,2]
# print(a is b)
# print(a is c)
# str ="helloworld"
# str1=(str[0:5:2])
# print(str1)
# print(str)
# print(id(a))
# print(id(b))
# print(id(c))
# str = "hello world"
# print("h" not in "hello world")
# str1="DataScience"
# print(str1[1:-1][::-1][2:6])
# str= input("Enter your first name here:")
# str2 = (f' first three letter of first name {str[0,2]}')
# print(str2)
# str3 = input("Enter your last name")
# str4 = (f' The last two letters of last name{str3.endswith(str3[len-1])')
# print(str2)
# str5 = " _ ".join(str2 , str4)
# if(str[0] == "a" or str[0] == "e" or str[0] == "i" or str[0] == "o" or str[0] == "u"):
#     print("yes first index is vowel")
# else:
#     print("invalid")
# if((str3[-1] != "a") or (str3[-1] != "e") or (str3[-1] != "i") or (str3[-1] != "o") or (str3[-1] != "u")):
#     print("last number is consonant")
# else:
#     print("invalid")  


# a = 10
# print(a)
# print(type(a))

# num = int(input("ENter a number: "))
# print(f'the number which you are entered is {num}')

# str = "one - two - three - four - five"
# str1=(str[0:9:2])
# print(str1)
# print(str)
# print(str.find("G"))
# print(str.replace("shreya","shinu"))
# print(str.split(" -",2))
# print(type([]))

# 8 bit = 1 byte
# 1024 byte = 1 kb
# 1024 kb = 1 mb
# b = 0,1
# O = 0,1,2,3,4,5,6,7
# D = 0,1,2,3,4,5,6,7,8,9
# H = 10 = A, 11 = B, 12 = C

# a =5
# b=3
# print(a & b)
# print(id(a))
# print(id(b))
# a = 0b0101
# b = 0b0011
# c= a & b
# print(bin (c))
# print(c)
# age = int(input("Enter your age here: "))
# if(age>=18):
#     print("You are elligible for vote")
# else:
#     print("You are not elligible for vote")

# marks = int(input("Enter your marks here: "))
# if(marks>=90):
#     print("Your Grade is A+")
# if(marks>50 and marks<80):
#     print("Your Grade is A")
# if(marks>30):
#     print("You are pass")
# else:
#     print("Best Try good luck!!")
    
# marks = int(input("Enter your marks here: "))
# if(marks>=90):
#     print("Your Grade is A+")
# elif(marks>50 and marks<80):
#     print("Your Grade is A")
# elif(marks>30):
#     print("You are pass")
# else:
#     print("Best Try good luck!!")

# num1=int(input("Enter your number here: "))
# num2=int(input("Enter your number here: "))
# num3=int(input("Enter your number here: "))
# if(num1>num2 and num1>3):
#     print("num1 is greater")
# elif(num2>num3):
#     print("num2 is greater")
# else:
#     print("num3 is greater")

# age = int(input("Enter your age for elligibility check: "))
# has_voter_id = input("Have you voter id card (type yes or no)here ")
# if(age >18):
#     if (has_voter_id == "yes"):
#         print("You are elligible")
#     else:
#         print("Get your voter id")
# else:
#     print("Your age is not elligible for vote")

# age = int(input("Enter your age for elligibility check: "))
# # has_voter_id = input("Have you voter id card (type yes or no)here ")
# voter_id = bool(input("do you have voter id: "))
# if((age >18) and (voter_id)):
#     # if (has_voter_id == "yes"):
#     #     print("You are elligible")
#     # else:
#     #     print("Get your voter id")
#     print("you are elligible")
# else:
#     print("Your age is not elligible for vote")

# num = int(input("Enter your number here: "))
# if(num>0):
#         print("The number is greater to zero")
# else:
#     if(num == 0):
#         print("the number is equal to zero")
#     else:
#         print("The number is negative you ar entered")

# num = int(input("Enter the number: "))

# if(num >= 0):
#     if(num == 0):
#         print("Zero")
#     else:
#         print("positive")
        
# else:
#     print("Negative")

# age = int(input("Enter your age here: "))
# ans = "Adult" if(age>=18) else "Not Adult"
# print(ans)

# num = int(input("Enter your num: "))
# message = "Even" if (num%2==0) else "odd"
# print(message)

# marks = int(input("Enter your marks here: "))
# message = "Pass" if (marks>40) else "Fail"
# print(message)

# num1 = int(input("Enter your first num here: "))
# num2 = int(input("Enter your second num here: "))
# message = "num1 is greater" if (num1>num2) else "num2 is greater"
# print(message)

# text = 'Python'
# print(text[1:-1][::-1][2:])
# print(5 + 2 * 3)