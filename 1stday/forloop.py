# name = input("Enter your name here: ")
# for i in name:
#     print(i)
#     if(i=="s"):
#         print("This is something special")

#list
# colors = ["Red", "Green", "Blue", "Yellow"]
# for color in colors:
#     print(color)
#     for i in color:
#         print(i)

# for k in range(5):
#     print(k + 1)
    
# for k in range(1,9):
#     print(k)

# for k in range(1,12,3):
#     print(k)

# text = input("Enter a string: ").lower()
# vowel_count = 0

# for char in text:
#     if char in "aeiou":
#         vowel_count += 1

# print("Number of vowels:", vowel_count)

# for i in range(1,11,2):
#     print(i+1,end=",")

# even = 0
# odd = 0
# for i in range(0,31):
#     if(i%2==0):
#         print(i,end=",")
#         even+=1
#     elif(i%2!=0):
#         # print(i,end=",")
#         odd+=1
#     else:
#         print("nothing")
# print(f"The even numbers are {even}")
# print(f"The odd numbers are {odd}")

# odd = even = 0
# odd_num = ""
# even_num = ""

# for i in range(1, 31):
#     if i % 2 == 0:
#         even += 1
#         even_num += str(i) + " "
    
#     else:
#         odd += 1
#         odd_num += str(i) + " "

# print("count of odd numbers from 1 to 31",odd)
# print("count of even numbers from 1 to 31",even)
# print()
# print(even_num)
# print(odd_num)

# s = "devsena"
# for i in range(len(s)):
#     if(i%2==0):
#         print(s[i])

# for i in range(10,0,-1):
#     print(i,end=",")
# +1 says lower to higher
# -1 says higher to lower


# name = input("Enter your name here: ")
# len = 0
# for i in name:
#     len += 1
# print(len)

# for i in range(1,11):
#     print(i)

# for i in range(0,51):
#     if(i%2==0):
#         print(i)

# chars = "python"
# for char in chars:
#     print(char)

# for i in range(1,6):
#     i *=i
#     print(i)

# for i in range(10,0,-1):
#     print(i)

# sum=0
# for i in range(1,101):
#     sum +=i
# print(sum)

# name = input("Enter your string here: ")
# count = 0
# for i in name:
#     if(i in "aeiouAEIOU"):
#         count+=1
# print(count)

# lists = [-1,-2,345612,1,2,3,4,5,6,78,9,10910,910,10]
# print("The positive numbers are: ")
# for list in lists:
#     if list>0:
#         print(list)

# num = int(input("Enter your number here: "))
# factorial = 1
# for  i in range(1,num+1):
#     factorial *= i
# print(factorial)

# table = int(input("Enter your number for multipliation here: "))
# for i in range(1,11):
#     print(f"{table} X {i} = {table * i}")

# num = int(input("Enter your number here: "))
# for i in range(1,11):
#     print(num * i)

# sums = int(input("Enter your number here: "))
# total=0
# for sum in range(1,sums+1):
#     total+=sum
# print(total)

# names = input("ENter your name here: ")
# vowels = 0
# consonant=0
# for char in names:
#     if(char in "aeiouAEIOU"):
#         vowels+=1
#     else:
#         consonant+=1
# print(vowels)
# print(consonant)