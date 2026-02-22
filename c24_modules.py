# Modules in Python

# Different Ways To Import Module

# Ist Way
# import random
# a = random.randint(1,5)
# print(a)

# IInd Way
# import random as r
# a = r.randint(1,5)
# print(a)

# IIIrd Way
# from random import *
# a = randint(1,5)
# print(a)

# IVth Way
from random import randint,randrange        # To Import Particular Functions
a = randint(1,5)
print(a)