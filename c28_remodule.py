# RE Module  (re means regular expression)
import re

str1 = "Hi Python is a Programming Language"

print(str1)

print(re.sub("Hi","Hello",str1))                # Replaces substring in a string

print(re.findall("P",str1))                     # Finds all substring in a string

print(re.match("Hi",str1))                      # Searches start of a String

print(re.search("Py",str1))                     # Searches full string