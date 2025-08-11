# for i in range(1,6):
#     print("Hello")

# for i in range(1,11):
#     print(i)

# even = 0 
# for i in range(1,21):
#     if(i%2==0):
#         print(i)
#         even+=1
# print(even)

# for i in range(1,11):
#     print(i)

# even=0
# count = 0
# for i in range(1,21):
#     if(i%2==0):
#         # print(i)
#         count += 1
#         even += i
#         print(i)
# print(f"The number of evens are: {count}")
# print(f"The sum of evens are: {even}")

# even=odd=0
# # odd_num =""
# # even_num = ""
# sum_even = 0
# sum_odd=0
# for i in range(1,21):
#     if(i%2==0):
#         # print(i)
#         sum_even += i
#         even += 1
#         # print(i)
#         # even_num += str(i)+" "
#     else:
#         odd+=1
#         sum_odd+=i
#         # odd_num += str(i)+" "
# # print(f"The number of evens are: {count}")
# # print(f"The sum of evens are: {even}")
# print(f"The count of odd numbers from 1 to 21: {odd}")
# print(f"The count of even numbers from 1 to 21: {even}")
# print(f"The sum of odd numbers from 1 to 21: {sum_odd}")
# print(f"The sum of even numbers from 1 to 21: {sum_even}")

# mul = int(input("Enter your number here: "))
# for i in range(1,11):
#     # mul *= i
#     print(f"{mul} x {i} = {mul * i}")

# num = int(input("Enter your number here: "))
# sum=0
# for i in range(1,num+1):
#     sum += i
# print(sum)

# name = input("Enter your name here: ")
# for char in name:
#     print(char)

# i = 0
# j = 0
# for i in range(1,5):
#     for j in range(1,i):
#         j+=i
#         print("*",end="")
#     print("*")

# i = 0
# j = 0
# for i in range(1,5):
#     for j in range(1,i):
#         j+=i
#         print(j,end="")
#     print(i)

# num = int(input("ENter you number here: "))
# fact = 1
# for i in range(1,num+1):
#     fact *= i
# print(f"The Factorial of your entered number is: {fact}")

# name = input("ENter your text here: ")
# rev = ""
# for char in name:
#     rev = char + rev
# print(rev)

# name = input("ENter your name here: ")
# count = 0
# vowels = 0
# consonant = 0
# for char in name:
#     if(char in "aeiouAEIOU"):
#         vowels+=1
#     else:
#         consonant+=1
# print(f"The vowles of your given text is: {vowels}")
# print(f"The consonant of your given text is: {consonant}")

# num = int(input("Enter your number here: "))
# original = num
# sum = 0
# length = len(str(num))
# for i in range(length):
#     digit = num % 10
#     sum += digit
#     num = num//10
# print(f"The sum of {original} is: {sum}")

# for i in range(1,101):
#     if((i%3==0) and (i%5==0)):
#         print(i)

# for i in range(1,11):
#     print(i*i)

# list = [1,2,-3,-4,5,6,7,8,9,10,0,0,10]
# for i in list:
#     if(i>=0):
#         print(i,end=",")

# name = input("Enter your text here: ")
# vowels = 0
# for char in name:
#     if(char not in "aeiouAEIOU"):
#         print(char,end="")

# num = int(input("Enter your number here: "))
# i=0
# while(i<num+1):
#     print(i)
#     i+=1

# num = int(input("Enter your number here: "))
# even = 0
# odd = 0
# i = 0
# while(i<num+1):
#     if(i%2==0):
#         print(i)
#         even += i
#     else:
#         odd += i
#     i+=1
# print(f"The sum of even's are: {even}")
# print(f"The sum of odd's are: {odd}")

# num = int(input("Enter your number here (for countdown): "))
# i = 10
# while(i>num-1):
#     print(i)
#     i-=1

# num = int(input("Enter your number here: "))
# sum = 0
# i = 0
# while(i<num+1):
#     sum+=i
#     i+=1
# print(f"The sum upto {num} is: {sum}")

# num = int(input("ENter your number here: "))
# i = 0
# while(i<num+1):
#     print(i)
#     i+=1

# num = int(input("Enter your number here: "))
# rev = 0
# while(num>0):
#     digit = num%10
#     rev = rev * 10 + digit
#     num = num//10
# print(f"The reverse number is: {rev}")

# num = int(input("Enter a number: "))
# original = num
# rev = 0
# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num //= 10
# if original == rev:
#     print("Palindrome!")
# else:
#     print("Not a palindrome.")

# while True:
#     user_input = input("Type something (or 'exit' to stop): ")
#     if user_input == "exit":
#         print("You are exit from the loop")
#         break
#     print("You typed:", user_input)


# for i in range(1,101):
#     print(i)

# for i in range(1,51):
#     if(i%2==0):
#         print(i)
#     i+=1

# num = int(input("Enter your number here: "))
# for i in range(0,10):
#     i+=1
#     print(num*i)

# num = int(input("Enter your number here: "))
# fact = 1
# for i in range(1,num+1):
#     fact *= i
# print(fact)

# name = input("ENter your string here: ")
# rev = ""
# for char in name:
#     rev = char + rev
# print(rev)

# name = input("ENter your string here: ")
# vowels = 0
# consonant = 0
# for char in name:
#     if(char in "aeiouAEIOU"):
#         vowels += 1
#         print(f"The vowel in a string is: {char}")
#     else:
#         consonant += 1
#         print(f"The consonant in a string is: {char}")
# print(f"vowels: {vowels}")
# print(f"consonants: {consonant}")

# list = [1,2,-3,-4,5,6,7,8,90,10]
# for num in list:
#     if(num>=0):
#         print(num)

# list = [1,2,3,4,5,6,7,8,90,10]
# sum = 0
# for elements in list:
#     sum += elements
# print(sum)

# name = input("Enter your string here: ")
# for char in name:
#     print(char)

# for i in range(1,101):
#     if((i%3==0) and (i%5==0)):
#         print(i)

# num = int(input("Enter your number here: "))
# rev = 0
# while(num>0):
#     digit=num%10
#     rev = rev * 10 + digit
#     num = num //10
# print(rev)

# num = int(input("Enter your number here: "))
# palindrome = 0
# original = num
# while(num>0):
#     digit = num%10
#     palindrome = palindrome*10 + digit
#     num = num // 10
# if(palindrome == original):
#     print(f"Yes it's a palindrome: {original}")
# else:
#     print(f"No it's not a palindrome: {original}")

# num = int(input("Enter your number here: "))
# sum = 0
# while(num>0):
#     digit = num%10
#     sum += digit
#     num = num//10
# print(sum)

# num = int(input("Enter your number here: "))
# count = 0
# while(num>0):
#     count += 1
#     num = num//10
# print(count)

# num = int(input("ENter your number here: "))
# largest = 0
# while(num>0):
#     digit = num%10
#     if(digit>largest):
#         largest = digit
#     num //= 10
# print(largest)

# num = int(input("Enter your number here: "))
# fact = 1
# i = 1
# while(i<num+1):
#     fact *= i
#     i+=1
# print(fact)