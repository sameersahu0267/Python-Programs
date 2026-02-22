import matplotlib.pyplot as plt

emp = ['A','B','C','D','E','F']
sal = [35000,25000,40000,35000,50000,30000]

# Bar Chart
plt.bar(emp,sal,color="pink",edgecolor="red",hatch=".")

# Horizontal Bar Chart
# plt.barh(emp,sal)

plt.title("Bar Graph")
plt.xlabel("Employee")
plt.ylabel("Salary")

plt.show()