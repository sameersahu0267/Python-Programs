# Tuple are Immutable

t = ("Python", 4, "Sameer", 7.8, 's')
t2 = (5,8,2,4,9,5,3,7,6,5)
print(t)
print(t2)

# Tuple Methods
print(t2.count(5))          # Count occurence of an Element
print(t.index(4))           # Print index of an Element
print(len(t2))              # Print Length of Tuple
print(t + t2)               # Concatenation
print(t * 2)                # Multiplication
print(t2[1:7])              # Tuple Slicing
print(sum(t2))              # Sum all Elements
print(sorted(t2))           # Sort all Elements