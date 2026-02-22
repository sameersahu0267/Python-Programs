# Set are Mutable
# Set has no Duplicate Value

s1 = {10,7,4.5,15,5,'s',12,"Sameer"}
s2 = {1,5,2,8.8,'a',12,"Sameer"}

print(s1)
print(type(s1))

# Set Methods
s1.add(45)                   # Add Element in Set
print(s1)
s1.remove(7)                 # Remove Element
print(s1)
print(s1.union(s2))          # Union of Sets
print(s1.intersection(s2))   # Intersection of Sets
print(s1 - s2)               # Difference of Sets
print(s2 - s1)