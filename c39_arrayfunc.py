import numpy as np

# l1 = [45,63,71,30,84]
# arr1 = np.array(l1)
# print(arr1)
# dim1 = np.ndim(arr1)                            # Display Dimension of Array
# sp1 = np.shape(arr1)                            # Display Shape of Array
# sz1 = np.size(arr1)                             # Display Total no. of Elements

# print("Dimension of arr1 is",dim1)
# print("Shape of arr1 is",sp1)
# print("Total no. of Element in arr1 is",sz1)
# print(arr1.dtype)                               # Display Datatype of Element in Array

# l2 = [[1,2,3],[4,5,6],[7,8,9]]
# arr2 = np.array(l2)
# print(arr2)
# dim2 = np.ndim(arr2)
# sp2 = np.shape(arr2)
# sz2 = np.size(arr2)

# print("Dimension of arr2 is",dim2)
# print("Shape of arr2 is",sp2)
# print("Total no. of Element in arr1 is",sz2)

# a1 = np.linspace(1,10,6)                    # Create 1D Array with evenly spaced no.(start,end,size)
# print(a1)

# a2 = np.arange(5,25,5)                      # Create 1D Array [start,end(excluded),interval]
# print(a2)

# z1 = np.zeros(5)                            # Create Array and fill with 0s
# z2 = np.zeros((2,3))
# print(z1)
# print(z2)

# o1 = np.ones(4)                             # Create Array and fill with 1s
# o2 = np.ones((3,2))
# print(o1)
# print(o2)

# e = np.eye(3)                               # Create 2D Array and fill diagonal with 1s else 0s
# print(e)

# d = np.diag([2,4,6,8])                      # Create 2D Array and fill diagonal with x else 0s
# print(d)

# f = np.full((2,3),8)                        # Create Array and fill with x[(row,col),no.]
# print(f)

# r1 = np.random.rand(2,3)                    # Create Array and fill with random no. b/w 0 and 1
# print(r1)
# r2 = np.random.randint(1,10,(2,3))          # Create Array and fill with random no.[start,end,size]
# print(r2)

l = [11,22,33,44,55,66,77,88,99,45,18,23]

# # Creating 1D Array
arr = np.array(l)
print(arr)

# # Converting 1D Array into 2D Array
# arr = arr.reshape(3,4)                      # Change Dimension of Array
# print(arr)
# arr = arr.reshape(4,3)
# print(arr)
# arr = arr.reshape(2,6)
# print(arr)

# # Converting 2D Array into 3D Array
# arr = arr.reshape(2,3,2)
# print(arr)

# print("\n")

# arr1 = np.array(l)
# arr1 = arr1.reshape(4,3)
# print(arr1)
# print(arr1.T)               # Display Transpose of Matrix