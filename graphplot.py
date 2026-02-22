import matplotlib.pyplot as pt
import numpy as np

# Line Graph
# days = [1,2,3,4,5,6,7,8]
# temp = [20,10,33,15,45,30,35,28]
# pt.plot(days,temp,marker='o')
# pt.xlabel('Days')
# pt.ylabel('Temperature')
# pt.title('Days-Temperature Graph')
# pt.show()

# Bar Graph
# category = ['A','B','C','D','E','F','G','H']
# value = [18,25,15,30,28,40,35,50]
# pt.bar(category,value,hatch='*')
# pt.xlabel('Category')
# pt.ylabel('Value')
# pt.show()

# Histogram
# x = np.array([1,1,1,2,2,3,3,3,3,4,4,4,4,4,4,5,5,5,5,5])
# y = np.array([2,4,6,8,10])
# error = np.array([0.5,0.4,0.6,0.5,0.7])
# pt.hist(x,bins=9, color='red', edgecolor='black',alpha=0.5,density=True)
# pt.title("Histogram")
# pt.xlabel("Value")
# pt.ylabel("Frequency")
# pt.show()

# Error Bar
# x = np.array([1,2,3,4,5])
# y = np.array([2,4,6,8,10])
# error = np.array([0.5,0.4,0.6,0.5,0.7])
# pt.errorbar(x,y,yerr=error, fmt='o', color='black',ecolor='red',capsize=5, label='Error Bar')
# pt.title("Error Bar")
# pt.xlabel("X")
# pt.ylabel("Y")
# pt.legend()
# pt.show()

# Scatter
# x = np.array([1,2,3,4,5])
# y = np.array([2,4,6,8,10])
# pt.scatter(x,y,color='red',s=100,marker='o')
# pt.title("Scatter Plot")
# pt.xlabel("X")
# pt.ylabel("Y")
# pt.show()

# Contour with Levels
# x = np.array([0,1,2])
# y = np.array([0,1,2])
# X,Y = np.meshgrid(x,y)
# Z = X + Y
# print("X:\n",X)
# print("Y:\n",Y)
# print("Z:\n",Z)
# pt.contour(X,Y,Z,levels=[1,2,3])
# pt.title("Contour with Levels [1,2,3]")
# pt.xlabel("X")
# pt.ylabel("Y")
# pt.colorbar()
# pt.show()

# Contour with Levels
x = np.linspace(1,100,10)
y = np.linspace(2,200,10)
X,Y = np.meshgrid(x,y)
Z = X + Y
print(x,y)
print(X,Y)
pt.figure(figsize=(5,4))
pt.contour(X,Y,Z,levels=2)
pt.colorbar()
pt.title("Contour Plot")
pt.xlabel("X")
pt.ylabel("Y")
pt.show()
