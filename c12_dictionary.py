# Dictionary are Mutable
# Cannot have Duplicate Keys

marks = {"Sameer":98, "Sumeet":96, "Siddharth" : 92, "Akash":93, "Gopal":92}
print(marks)
print(marks["Sameer"])

# Dictionary Functions
print(marks.items())                            # Print all items in form of Tuple
print(marks.keys())                             # Print all Keys
print(marks.values())                           # Print all Values
marks.update({"Sameer":99, "Ayush":94})         # Update or Add Element
print(marks)
print(marks.get("Shobhit"))                     # Get the Value OR Returns None if Element not Found
