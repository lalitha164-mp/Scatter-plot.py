import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Hours": [1, 2, 3, 4, 5],
    "Marks": [20, 35, 50, 65, 80]
}

df = pd.DataFrame(data)

plt.scatter(df["Hours"], df["Marks"])
plt.title("Scatter Plot")
plt.xlabel("Hours")
plt.ylabel("Marks")
plt.show()
