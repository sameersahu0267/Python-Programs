# Random Module
import random as r

# a = r.random()                      # Generate random float btw 0.0 and 1.0(not included)
# print(a)

# b = r.uniform(10,20)                # Generate random float btw x and y(included)
# print(b)

# c = r.randint(10,20)                # Generate random integer btw x and y(included)
# print(c)

# d = r.randrange(1,20,2)             # Generate random integer btw x and y(not included) with steps
# print(d)

# l = [55,99,77,44,33,88,11]
# e = r.choice(l)                     # Generate random value from a sequence
# print(e)

# colors = ["Blue","Red","Black","White"]
# f = r.choices(colors,[4,2,3,1],k=10)    # Generate n random values from a sequence with Priority
# print(f)                                # Values may Repeat

# l2 = [12,43,89,45,56,18]
# g = r.shuffle(l2)                   # Shuffles the given List
# print(l2)

# fruits = ["Mango","Apple","Banana","Papaya","Grapes"]
# h = r.sample(fruits,k=3)                # Generate n random values from a sequence
# print(h)                                # Values must be Unique

r.seed(10)                              # Generates same output for a particular seed
i = r.randrange(1,100)
print(i)
