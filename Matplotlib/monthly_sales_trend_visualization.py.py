import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Month":["Jan","Feb","Mar","Apr","May"],
    "Sales":[100,120,90,150,170]
})
#For Line Graph

plt.plot(df["Month"],
         df["Sales"])

plt.title("Monthly Sales")
plt.xlabel("X")
plt.ylabel("Y")

plt.show()

#For Bar Graph

plt.bar(df["Month"],df["Sales"])

plt.show()