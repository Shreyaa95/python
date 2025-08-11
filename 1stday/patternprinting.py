# for i in range(1,4):
#     for j in range(1,5):
#         print("*",end = "")
#     print("*")

# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end = "")
#     print()

# num1 = int(input("Enter your i here: "))
# num2 = int(input("Enter your j here: "))
# for i in range(1,num1+1):
#     for j in range(0,num2+1):
#         print("*",end="")
#     print("*")

# for i in range(1,5):
#     for j in range(1,i):
#         print(j,end="")
#     print(i)

# for i in range(4,0,-1):
#     for j in range(1,i):
#         print(j,end="")
#     print(i)

# for i in range(1,5):
#     for j in range(i):
#         print(i,end="")
#     print()

# for i in range(1,6):
#     for j in range(i+1):
#         print("Hello")
# print("TM")

# for i in range(1,6):
#     for j in range(1,6):
#         print(i,j)

# for i in range(1,3):
#     for j in range(1,3):
#         for k in range(1,4):
#             print(i,j,k)

# num =1
# for i in range(1,5):
#     for j in range(i):
#         print(num,end=" ")
#         num+=1
#     print()

# for i in range(5):
#     if i==3:
#         break
#     print(i)

# rows = 5

# for i in range(1,rows+1):
#     print(" "*(rows-i),end="")
#     print("*"*(2*i-1))

# for i in range(1, 8):
#     for j in range(1, i + 1):
#         for k in range(1, 8):
#             print(i, j, k)

#         print(i + 1)

#         print("Hello" * i)

#     print("Google goodies")

# print("Nidhi Nepotism...")

# for i in range(1,6):
#     for j in range(1,6):
#         print("*",end="")
#     print("*")

# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()

# for i in range(6,1,-1):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()

# for i in range(1,5):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# for i in range(1,5):
#     for j in range(1,i+1):
#         print(i,end="")
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end="")
#     print("*")

# for i in range(1,5):
#     if(i==3):
#         continue
#     print(i)

# for i in range(1,21):
#     if(i%2==0):
#         continue
#     print(i)

# for i in range(1,21):
#     if(i==3):
#         pass
#     print(i)

# for i in range(1,16):
#     print("*",end="")
#     if (i%5==0):
#         print()

# for i in range(1,6):    #row
#     for i in range(1,6):  #column
#         print("*",end="")
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()


# row = 5
# for i in range(1,row+1):
#     for j in range(row-i):
#         print(" ",end="")
#     for k in range(i):
#         print("*",end=" ")
#     print()

# row = 5
# for i in range(1,row-1):
#     for j in range(row+i):
#         print(" ",end="")
#     for k in range(i):
#         print("*",end=" ")
#     print()

# rows = 5

# # Top half
# for i in range(1, rows + 1):
#     for j in range(rows - i):
#         print(" ", end="")
#     for k in range(i):
#         print("*", end=" ")
#     print()

# # Bottom half
# for i in range(1, rows):
#     for j in range(i):
#         print(" ", end="")
#     for k in range(rows - i):
#         print("*", end=" ")
#     print()

# for i in range(1,6):
#     print("*")
# for j in range(1,6):
#     print("","*",end="")
# for k in range(1,6):
#     print("*")
# # for k in range(1,6):
# #     print("     ","*")


for i in range(1,6):
    for j in range(1,6):
        if (i==2 and j==2):
            break
        elif (i==3 and j==2):
            break
        elif (i==4 and j==2):
            break
        elif(j==5):
            print("*")
        print("*",end="")
    print()