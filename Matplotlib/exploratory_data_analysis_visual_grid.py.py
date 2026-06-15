import pandas as pd
import matplotlib.pyplot as plt

sales_df = pd.DataFrame({
    "Month": ["Jan","Feb","Mar","Apr","May"],
    "Sales": [100,120,90,150,170]
})

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.plot(sales_df["Month"],sales_df["Sales"],marker="o")
plt.title("Monthly Sales")

plt.subplot(1,2,2)
plt.bar(sales_df["Month"], sales_df["Sales"])
plt.title("Sales Comparison")

plt.tight_layout()
plt.show()