import pandas as pd

# Pandas Series(Labeled 1D Data Structure)
s1 = pd.Series([10,20,30,40,50])
print(s1)

# Pandas Series(Labeled 1D Data Structure) with custom index
s2 = pd.Series([11,22,33,44,55],index=['a','b','c','d','e'])
print(s2)

price = [100,200,300,400,500]
s3 = pd.Series(price,index=['Pen','Book','Shirt','Mouse','Shoes'])
print(s3)

data = {'Math':90,'Comp':89,'Eng':85}
s4 = pd.Series(data)
print(s4)
