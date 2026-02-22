import pandas as pd

# Pandas DataFrame(Labelled 2D Data Structure)
# d = {"Name":["Sameer","Sumeet","Akash"],"Marks":[95,93,90],"Age":[21,22,24]}
# df1 = pd.DataFrame(d)
# print(df1)

# Pandas DataFrame(Labelled 2D Data Structure) with custom index
# d1 = {"Item":["Book","Pen","Shirt"],"Price":[300,50,550]}
# df2 = pd.DataFrame(d1,index=['A','B','C'])
# print(df2)
# print("Shape is :",df2.shape)
# print("Size is :",df2.size)

# df3 = pd.DataFrame([[1,2,3],[4,5,6]],columns=['A','B','C'],index=['X','Y'])
# print(df3)

# Adding New Column
# d1 = {"Name":["Sameer","Sumeet","Akash"],"Marks":[95,93,90]}
# df2 = pd.DataFrame(d1)
# print(df2)
# df2["Age"] = [21,22,24]
# print(df2)

# Deleting Row
# df2 = df2.drop(index=[2])
# print(df2)
