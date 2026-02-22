import pandas as pd

df = pd.read_csv("stu.csv")
print(df)

df1 = df[df["Marks"]>92]
print("Student with Marks Greater than 92\n",df1)

df2 = df[df["Age"]<23]
print("Student with Age Less than 23\n",df2)

# Renaming Column Name
df = df.rename(columns={"Marks":"Percent"})
print(df)