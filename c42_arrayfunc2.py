import numpy as np

arr1 = np.arange(1,5)
arr2 = np.arange(1,13).reshape(3,4)
print(arr1)
print(arr2)

# print(np.flip(arr1))        # Reverse or Flip Array
# print(np.flip(arr2))

# print(arr2.flatten("C"))       # Converts Matrix into 1D Array(Row Major)
# print(arr2.flatten("F"))       # Converts Matrix into 1D Array(Column Major)
# print(arr2.flatten("K"))       # Converts Matrix into 1D Array(Memory Occurence)

arr3 = arr2.ravel()             # Converts Matrix into 1D Array (Also change the original marix)
arr3[0] = 88
print(arr3)
print(arr2)
