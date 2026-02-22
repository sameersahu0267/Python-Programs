s = input("Enter a String : ")
s1 = s.lower()
v=d=w=c=sc=0
for i in range(0,len(s1)):
    if s1[i]=='a' or s1[i]=='e'or s1[i]=='i' or s1[i]=='o' or s1[i]=='u':
        v=v+1
    elif s1[i]==" ":
        w=w+1
    elif s1[i]>='0' and s1[i]<'9':
        d=d+1
    elif s1[i]>='a' and s1[i]<='z':
        c=c+1
    else :
        sc=sc+1
    
print("String Contains :")
print("Vowels :- ",v)
print("Consonants :- ",c)
print("Digits :- ",d)
print("Spaces :- ",w)
print("Special Characters :- ",sc)