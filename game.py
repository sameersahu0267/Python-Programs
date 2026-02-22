import random as r
x = r.randrange(1,5000)
c = 0
while True:
    n = int(input("Guess the Number :- "))
    c = c+1
    if(n==x):
        print("Correct Guess!!")
        break
    elif(n>x):
        print("You Entered a Greater No.!! Try to Enter Smaller No.")
    else:
        print("You Entered a Smaller No.!! Try to Enter Greater No.")

print("You Take",c,"Attempts To Guess")