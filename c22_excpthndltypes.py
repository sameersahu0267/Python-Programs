# Types of Exception Handling
# We can use Multiple Except Statement inside try block


# Import Error
# try:
#     import mahh
# except ImportError:
#     print("Module Name is Incorrect!!")

# Index Error
# try:
#     a = "Hello"
#     print(a[7])
# except IndexError:
#     print("Check for Index!!")

# Name Error
# try:
#     a=5
#     print(b)
# except NameError:
#     print("Check Variable Name!!")

# Overflow Error
# import math
# try:
#     x = math.exp(1000)
#     print(x)
# except OverflowError:
#     print("Calculation Limit Exceeds!!")

# Zero Division Error
# try:
#     a = 10/0
#     print(a)
# except ZeroDivisionError:
#     print("Cannot Divide Number by Zero!!")

# Value Error
# try:
#     a = int("abc")
# except ValueError:
#     print("Insert Correct Value!!")

# Type Error
a = "abc"
b = 10
try:
    c = a+b
    print(c)
except TypeError:
    print("Incompatible DataType!!")
