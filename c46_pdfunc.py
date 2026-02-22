import pandas as pd

df = pd.read_csv("stu1.csv")
print(df)

# Delete NaN Rows
# print(df.dropna())

# Filling Default Value to NaN
# print(df.fillna('X'))

# Check for NaN in Each Value and return True or False
# print(df.isnull())

# Return Total no. of NaN in each Column
# print(df.isnull().sum())