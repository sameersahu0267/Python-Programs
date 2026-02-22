import numpy as np
l1 = [1,9,4,3,8,5,2,6,7]
l2 = [8,2,4,6,5,1,9,7,3]
arr1 = np.array(l1)
arr2 = np.array(l2)
# print(arr1)
# print(arr2)

# Operations on 1D Array
# print(arr1 + 5)
# print(arr1 - 4)
# print(arr1 * 3)
# print(arr1 ** 2)
# print("\n")
# print(arr1 + arr2)
# print(arr1 - arr2)
# print(arr1 * arr2)

# Creating 2D Array
arr3 = arr1.reshape(3,3)
arr4 = arr2.reshape(3,3)
print(arr3)
print(arr4)

# Operations on 2D Array
# print(arr3 + 5)
# print(arr3 + arr4)
# print(arr3 - arr4)
print(arr3 * arr4)
print(arr3.dot(arr4))           # For Matrix Multiplication 