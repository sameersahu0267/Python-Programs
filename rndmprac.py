# Practice Questions
import random as r

# WAP to randomly shuffle a string
# s = input("Enter a String :- ")
# a = list(s)
# b = r.shuffle(a)
# c = ''.join(a)
# print(c)

# WAP to randomly pick multiple elements with replacement
# fruits = ["Mango","Apple","Banana","Papaya","Grapes"]
# f = r.choices(fruits,k=3)
# print(f)

# WAP to randomly pick multiple elements without replacement
# fruits = ["Mango","Apple","Banana","Papaya","Grapes"]
# f = r.sample(fruits,k=3)
# print(f)

# WAP to generate integer within a range
# a = r.randint(0,20)
# print(a)

# WAP to generate odd and even no. within a range
# odd = r.randrange(1,20,2)
# even = r.randrange(0,20,2)
# print("Odd no. is",odd)
# print("Even no. is",even)

# WAP to get a random element from a given List
# l = [44,77,22,99,11,33,88]
# a = r.choice(l)
# print(a)

# WAP to generate a random float no. btw 0 and 1
# a = r.random()
# print(a)

# WAP to generate a float no. within a range
# a = r.uniform(1,5)
# print(a)

# WAP to roll a dice 3 times and print the outcomes
# for i in range(1,4):
#     d = [1,2,3,4,5,6]
#     n = r.choice(d)
#     print(n)

# WAP to design a no. guessing game within a specified range and count the attempts
# x = r.randrange(1,100)
# c = 0
# print("!! NUMBER GUESSING GAME !!\n")

# while True:
#     n = int(input("Enter Number :- "))
#     c = c+1
#     if(n==x):
#         print("\nCorrect Guess!!")
#         break
#     elif(n<x):
#         print("You Entered a Smaller No.!! \nEnter Greater No.\n")
#     else:
#         print("You Entered a Greater No.!! \nEnter Smaller No.\n")

# print("You Take",c,"Attempts")