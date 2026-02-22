# Exception Handling in Python
# else and finally block are Optional

a = int(input("Enter First Number :- "))
b = int(input("Enter Second Number :- "))

try:
    c = a/b                                         # Code that may produce Error
    print("Division is",c)
except:
    print("Cannot Divide Number by Zero")           # Runs only when Error Occurs
else:
    print("Else Statement")                         # Runs only when Error Not Occur
finally:
    print("Finally Statement")                      # Runs Always

print("Program End")