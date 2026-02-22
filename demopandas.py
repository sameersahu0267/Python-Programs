import pandas as pd
s = pd.Series()
df = pd.DataFrame()
df1 = pd.DataFrame([{"name":"Sameer","score":95,"age":21}])
df2 = pd.DataFrame({"name":["A","B","C"],"score":[95,93,90],"age":[24,21,22]},index=[101,102,103])
df3 = pd.DataFrame([[1,2,3],[4,5,6],[7,8,9]],columns=['A','B','C'])
df4 = pd.DataFrame({"name":pd.Series(["A","B","C"],index=['a','b','c']),"score":pd.Series([95,93,90,81,89,91],index=['a','b','c','d','e','f'])})

# print(df1)
# print(df2)
print(df3)
# print(s)

# WAP to create a Dataframe for storing name and marks of students using list of list
# WAP that creates a data using dictionary

# WAP to create a dataframe from a dictionary of series
# df4 = pd.DataFrame({"name":pd.Series(["A","B","C","D","E","F"],index=['a','b','c','d','e','f']),"score":pd.Series([95,93,90,81,89,91],index=['a','b','c','d','e','f']),"age":pd.Series([25,24,23,20,19,18],index=['a','b','c','d','e','f']),"city":pd.Series(["Knp","Lkn","Dlh","Mum","Bng","Noi"],index=['a','b','c','d','e','f'])})
# print(df4)
# print()
# print(df4.replace({"Bng":"Una",89:99}))