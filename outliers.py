import pandas as pd
import scipy as sp

# IQR Method
d = pd.Series([-2,10,12,14,16,18,20,100])
Q1 = d.quantile(0.25)
Q3 = d.quantile(0.75)
IQR = Q3 - Q1
lb = Q1 - 1.5 * IQR
ub = Q3 + 1.5 * IQR
otl = d[(d<lb) | (d>ub)]
print(otl)

# Z-Score Method
