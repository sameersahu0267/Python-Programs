import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Salary":[25000,20000,50000,30000,45000,35000,30000,40000,45000,40000]
}

df = pd.DataFrame(data)

# Histogram
plt.hist(df["Salary"],bins=5,color="cyan")

plt.show()