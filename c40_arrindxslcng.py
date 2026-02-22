import numpy as np

# Indexing in 1D Array
# l1 = [45,29,80,67,99]
# arr1 = np.array(l1)
# for i in range(arr1.size):
#     print(arr1[i])

# Slicing in 1D Array
# arr2 = arr1[2:4]                # Slice Array(start,end(excluded))
# print(arr2)

# Indexing in 2D Array
l2 = [[1,2,3],
      [4,5,6],
      [7,8,9]]
arr3 = np.array(l2)
for i in range(3):
    for j in range(3):
        print(arr3[i,j])

# Slicing in 2D Array
arr4 = arr3[0:3,1:3]        # Slice Array(start_row : end_row , start_col : end_col)(end excluded)
print(arr4)