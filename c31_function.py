# Defining Function
def sum(a,b):           # a and b are Parameters
    c = a+b
    return c

def fact(n):
    f = 1
    for i in range(1,n+1):
        f *= i
    return f


# Calling Function
s = sum(10,25)          # 10 and 25 are Arguments
print(s)

x = int(input("Enter a Number :- "))
y = fact(x)
print("Factorial is",y)