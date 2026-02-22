# User Defined Module
import mymodule as mm

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = mm.grt(a,b)
d = mm.sml(a,b)

print("Greater No. is :",c)
print("Smaller No. is :",d)