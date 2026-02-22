import pandas as pd

s1 = pd.Series([10,11,12,13,14,15],index=['a','b','c','d','e','f'])
print(s1)
s2 = pd.Series({'Name':'A','Marks':95,'Class':'MCA'})
print(s2)

df1 = pd.DataFrame([[10,11,12],[13,14,15],[16,17,18]])
print(df1)
df2 = pd.DataFrame({'Name':['A','B','C'],'Marks':[93,90,95],'Age':[21,20,21]})
print(df2)


print(s1['b'])
print(s1.iloc[3])
print(s2['Name'])
print(s2.iloc[0])

print(df1[0])
print(df1.iloc[0])
print(df2[['Name','Age']])

print("\nMean is : ")
print(df2['Marks'].mean())
print(df2.mean(numeric_only=True))

print("\nStandard Deviation is : ")
print(df2['Marks'].std())
print(df2.std(numeric_only=True))
