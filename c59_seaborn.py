import seaborn as sns
import matplotlib.pyplot as plt

emp = [1,2,3,4,5,6]
sal = [35000,25000,40000,35000,50000,30000]

# Line Plot
# sns.lineplot(x=emp,y=sal)
# plt.show()

# Bar Plot
# sns.barplot(x=emp,y=sal)
# plt.show()

# Histogram
# sns.histplot(sal)
# plt.show()

# Scatter Plot
# sns.scatterplot(x=[2,4,6,8,9],y=[3,5,7,9,8])
# sns.scatterplot(x=[1,2,3,4,5],y=[2,4,5,6,8])
# plt.show()

# Box Plot
sns.boxplot(data=[10,12,14,16,50])
plt.show()

# Violin Plot
# sns.violinplot(data=sal)
# plt.show()