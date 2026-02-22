import pandas as pd

d1 = {"Name":["Sameer","Sumeet","Akash"],"Marks":[95,93,90]}
df1 = pd.DataFrame(d1)
print(df1)
# d2 = {"Name":["Sidharth","Gopal","Ayush"],"Marks":[89,90,91]}
# df2 = pd.DataFrame(d2)
# print(df2)

# Concatenation
# conc = pd.concat([df1,df2])
# print("Concatenation is\n",conc)

d3 = {"Name":["Sameer","Sumeet","Akash"],"City":["Unnao","Mumbai","Kanpur"]}
df3 = pd.DataFrame(d3)
print(df3)

# Merge
mer = pd.merge(df1,df3,on="Name")
print("Merge : \n",mer)

# Replacing Values in DataFrame
print(mer.replace({"Mumbai":"Vizag",90:92}))