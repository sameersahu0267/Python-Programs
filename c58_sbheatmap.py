import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

data = np.array([
    [70,71,72,80,75],
    [85,80,83,78,82],
    [60,63,65,68,70]
])

sns.heatmap(data,cmap="Blues")
plt.title("Basic Heat Map")
plt.show()