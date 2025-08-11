# Print numbers from 1 to 10 using a for loop.

# for i in range(10):
#     print(i+1)


# Print each character of a string using a for loop.
# chars = input("Enter your string here: ")
# for char in chars:
#     print(char)


# Write a for loop that prints all elements of a list.
# lists = [10,20,30,40,50]
# for list in lists:
#     print(list)
#     for i in lists:
#         print(i)


# Using a for loop, print the square of numbers from 1 to 5.
# for i in range(1,6):
#     print(f"The square of {i} is {i ** 2}")
# or
# squs = int(input("Enter your number for squaring the number here: "))
# for squ in range(1, squs +1):
#     print(f"The square of {squ} is {squ ** 2}")


# Write a Python program to print "Hello" 5 times using a for loop.
# for i in range(5):
#     print("Hello World")


# Count how many vowels are present in the string "education" using a for loop.
# text = input("Enter your string here: ")
# vowels = 0
# for char in text:
#     if char in "aeiou":
#         vowels += 1
# print(f"number of vowels in {text} = {vowels}")


# Reverse a string using a for loop.
# name = input("Enter your string here: ")
# reversed_text = ""
# for char in name:
#     reversed_text = char + reversed_text
# print(f"The Reversed string is: {reversed_text}")

# testquestion1
# name = input("Enter your string here: ")
# if ((name[0] == name[-1]) and (len(name)%2==0) or (name[0].isupper())):
#     print("Symmetric")
# else:
#     print("Asymmetric")   

# testquestion2
# name = input("Enter your string here: ")
# if((len(name)==5) and (name[len(name)//2] in "aeiouAEIOU") and (name[0]==name[-1])):
#     print("Match")
# else:
#     print("Not match")

# testquestion3
# num = int(input("Enter a number here: "))
# if(num%3==0):
#     if(num>50):
#         print("High Div3")
#     elif(num<10):
#         print("Low Div3")
#     else:
#         print("Mid Div3")
# else:
#     print("Not Div3")