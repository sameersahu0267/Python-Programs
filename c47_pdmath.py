import pandas as pd

df = pd.read_csv("stu.csv")
print(df)

print("Mean of Marks is : ",df['Marks'].mean())
print("Median of Marks is : ",df['Marks'].median())
print("Standard Deviation of Marks is : ",df['Marks'].std())
print("Maximum Marks is : ",df['Marks'].max())
print("Minimum Marks is : ",df['Marks'].min())
print("Sum of Marks is : ",df['Marks'].sum())
print("Product of Age is : ",df['Age'].product())
