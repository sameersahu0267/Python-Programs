import matplotlib.pyplot as plt

emp = ['A','B','C','D','E','F']
sal = [35000,25000,40000,35000,50000,30000]

# Pie Chart
plt.pie(sal,labels=emp)
plt.legend()
plt.show()