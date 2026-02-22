''' 1. WAP to demonstrate slicing, concatenation, joining of strings.
    2. Apply String method replace(), split(), lower(), and upper().
    3. Perform indexing, slicing, append, pop, reverse, remove and sort on list.
    4. Use list comprehension to create a new list from existing one.
    5. Demonstrate the difference between mutable and immutable types. '''


'''# Slicing in String
str1 = "Sameer"
str2 = "Sahu"
print(str1[1:4])
print(str1[-1])
print(str2[0:])
print(str2[:3])

# Concatenation in String
str3 = str1 + "~" + str2
print(str3)

# Joining in String
str4 = "_".join(str1)
print(str4)
print(type(str4))

# count() in String
print(str1.count("e"))

# len() in String
print(len(str2))

# replace() in String
print(str1.replace("e","i"))

# split() in String
str5 = str1.split("m")
print(str5)
print(type(str5))

#lower() and upper() in String
print(str1.lower())
print(str2.upper())'''


# Slicing in List
l1 = ["Hello","World","Sameer","Sahu"]
l2 = [1,2,3,"Python",1]

# Concatenation in List
l3 = l1 + l2 
print(l3)
print(type(l3))

# Joining in List
l4 = "^".join(l1)
print(l4)
print(type(l4))

# count() in List
print(l2.count(1))

# len() in List
print(len(l1))

# append() pop() in List
l2.append("SS")
print(l2)

l2.pop(1)
print(l2)

# reverse() remove() in List
l1.reverse()
print(l1)
l2.remove(1)
print(l2)