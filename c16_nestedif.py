a = int(input("Enter First Number :- "))
b = int(input("Enter Second Number :- "))
c = int(input("Enter Third Number :- "))

if(a>b):
    if(a>c):
        print(a," is Greater")
    else:
        print(c,"is Greater")
else:
    if(b>c):
        print(b,"is Greater") 
    else:
        print(c,"is Greater")