import numpy as np

data = [1,2,3,4,100]

mn = np.mean(data)
sd = np.std(data)
print(mn)
print(sd)

for x in data:
    z_scr = (x - mn) / sd 
    print(z_scr)
    if(z_scr > 1.5):
        print('Outliers : ',x)
