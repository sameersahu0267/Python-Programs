import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Salary" : [25000,50000,24000,30000,45000]
}
df = pd.DataFrame(data)

# Line Plot
plt.plot(df["Salary"],color="red",marker="o",linestyle="--")

plt.title("Employee - Salary Graph")
plt.xlabel("Employee -->")
plt.ylabel("Salary -->")

plt.grid()
plt.show()