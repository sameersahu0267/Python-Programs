import numpy as np

# Inter-Quartile Range For Outlier Detection
data = [0,1,20,21,22,23,24,25,30,90,100]

q1 = np.percentile(data,25)
q3 = np.percentile(data,75)
iqr = q3-q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

print("Outliers are : ")
for x in data:
    if(x < lower_bound or x > upper_bound):
        print(x)