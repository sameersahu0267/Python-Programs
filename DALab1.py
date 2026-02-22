# Program 1
'''x = 10
a = x * 5
print("Value of a is : ",a)'''

# Program 2
'''a = 10
print("Integer is ",a)
print(type(a))

b = 3.14
print("Float Value is ",b)
print(type(b))

c = "Python"
print("String is ",c)
print(type(c))'''

# Program 3
'''fruits = ["Apple","Banana","Mango"]
print("The List is :- ",fruits)
fruits.append("Orange")
print("After adding an item in List :- ",fruits)
print("The First Element of List is :- ",fruits[0])'''

# Program 4
'''fruits = ("Apple","Banana","Mango")
# fruits.append("Orange")   Tuple is Immutable
print("The Tuple is :- ",fruits)
print("The First Element of Tuple is :- ",fruits[0])
print("The Last Element of Tuple is :- ",fruits[-1])'''

# Program 5
'''a = {1,2,3,4,5}
print("Set is :- ",a)
a.add(6)
print("After Adding an Element :- ",a)
a1 = set([1,2,3,4,5])
a2 = set((6,7,8,9,0))
a2.add(5)
print(a2)'''

# Program 6
'''d = {"Name":"Sameer Sahu","Course":"Python"}
print("Dictionary is ",d)
print(d['Name'])
d["Section"] = "B"
print("After Adding an Element :- ",d)
d["Course"] = "Data Analytics"
print("After ng an Element :- ",d)'''


# Program 7     CALCULATOR

'''a = int(input("Enter First Number :- "))
b = int(input("Enter Second Number :- "))
c = input("Enter Operator : + , - , * , / , // , % , ** := ")

if (c == '+'):
    print("Answer is :- ",a+b)
elif (c == '-'):
    print("Answer is :- ",a-b)
elif (c == '*'):
    print("Answer is :- ",a*b)
elif (c == '/'):
    print("Answer is :- ",a/b)
elif (c == '//'):
    print("Answer is :- ",a//b)
elif (c == '%'):
    print("Answer is :- ",a%b)
elif (c == '**'):
    print("Answer is :- ",a**b)
else:
    print("Invalid Input!!")'''

# Program 8     Positive/Negative Number

'''a = int(input("Enter a Number :- "))
if(a==0):
    print("Entered Number is Zero")
elif(a>0):
    print("Entered Number is Positive")
else :
    print("Entered Number is Negative")'''

# Program 9 
n = 8
print("The Right Angle Triangle")
for i in range(1,n+1) :
    print("* "* i)
for i in range(1,n+1) :
    print("* "* (n-i))
