# Read Mode in Python File Handling
# Used to Read File

f = open("read.txt","r")            # Opening File

# d1 = f.read()                       # Reads full file (we can also pass n to read n characters)
# print(d1)

# d2 = f.readline()                   # Reads single line
# print(d2)

d3 = f.readlines()                  # Reads all or n lines in form of list
print(d3)

f.close()