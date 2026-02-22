# Write Mode in Python File Handling
# Used to Overwrite File

f = open("write.txt","w")

f.write("Sameer Sahu")                  # Overwrite Text in File
f.write("\nPython")

lines = ["\nHello"," World","\nProgramming"]
f.writelines(lines)                     # Overwrite Multiple Lines in File

f.close()