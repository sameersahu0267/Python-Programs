import pandas as pd

df1 = pd.read_csv("stu.csv")

# print(df1)

# print(df1.head(2))           # Prints First n Rows (By Default 5)
# print(df1.tail())           # Prints Last n Rows (By Default 5)

# print(df1.describe())       # Describe Data and Prints (mean, count, sd, min, max, etc)

# Data Selection
# print(df1["Name"])
# print(df1[["Name","Marks"]])

# Printing Particular Row
print(df1.iloc[0])