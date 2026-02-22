# List are Mutable

l = ["Hello", 4, "Sameer", 3.14, 's']
l1 = [3,8,1,19,7,45,20,18]
print(l)
l[0] = "Python"
print(l)

# List Slicing
print(l[1:4])
print(l[2])

# List Methods
l.append("Hello")               # Add Element at the End
print(l)
l.insert(3,"Sahu")              # Insert Element at index 3
print(l)
l1.reverse()                    # Reverse the List
print(l1)
l1.sort()                       # Sort the List in Ascending Order
print(l1)
l1.pop(3)                       # Delete Element at index 3
print(l1)
l1.remove(19)                   # Delete Particular Element
print(l1)
print(sum(l1))                  # Print Sum of all Elements
