import pandas as pd

df = pd.read_csv("stu.csv")
print(df)

# Sorting in Ascending Order
print("Marks in Ascending Order")
print(df.sort_values(by="Marks"))

# Sorting in Descending Order
print("Marks in Descending Order")
print(df.sort_values(by="Marks",ascending=False))