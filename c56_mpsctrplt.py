import matplotlib.pyplot as plt

age1 = [22,23,24,25,26,27]
sal1 = [40000,45000,50000,65000,80000,100000]
age2 = [22,23,24,25,26,27]
sal2 = [45000,55000,60000,70000,85000,110000]

# Scatter Plot
plt.scatter(age1,sal1,color="red")
plt.scatter(age2,sal2,color="blue")

plt.title("Scatter Plot")
plt.xlabel("Age")
plt.ylabel("Salary")

plt.show()