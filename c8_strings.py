# Strings are Immutable

name = "Sameer Sahu"
s = "0123456789"

# String Slicing
name1 = name[2:5]            # Ending Index does not include
print(name1)
name2 = name[2:]             # Print from index 2 till end
print(name2)
name3 = name[:5]             # Print till index 4
print(name3)
name4 = name[2]              # Print only index 2
print(name4)
name5 = name[-1]             # Print last character
print(name5)
name6 = name[-4:-1]          # Print from index -4 to -2
print(name6)
name7 = name[:]              # Print full String
print(name7)
s1 = s[1:9:2]                # Print from index 1 to 9 with skipping 2 index
print(s1)

# String Concatenation
print(name + s)
print("My name is "+ name)

# String Multiplication
print(name * 2)

# String Functions
print(len(name))                    # Print Length of String
print(name.endswith("hu"))          # Check String End with _ or not
print(name.startswith("sa"))        # Check String Starts with _ or not
print(name.capitalize())            # Capitalize first letter and converts all other letter to lower
print(name.title())                 # Capitalize first letter of each word
print(name.lower())                 # Convert all letter to small
print(name.upper())                 # Convert all letter to capital
print(name.count("e"))              # Count no. of time substring occur
print(name.find("h"))               # Find index of Substring
print(name.replace("e","i"))        # Replace substring with another substring
