import numpy as np

print("0-D Array")
a0 = np.array(23)
print(a0)
print(a0.ndim)

print("1-D Array")
a1 = np.array([1,2,3])
print(a1)
print(a1.ndim)

print("2-D Array")
a2 = np.array([[1,2],[3,4]])
print(a2)
print(a2.ndim)

print("3-D Array")
a3 = np.array([[[1,2],[3,4]],
               [[5,6],[7,8]]])
print(a3)
print(a3.ndim)
print(a3.flatten("K"))
print(a3.ravel)

# wap to create array using rand function , rand int and rand n
# wap to create 0d 1d 2d and 3d array
# wap to find the array attributes of a given array 
# wap to slice a 2d array into sub-matrices
# wap to demonstrate broadcasting using row and column vector
# wap to use universal function(U functions)
