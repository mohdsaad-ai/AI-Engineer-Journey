import pandas as pd
import matplotlib.pyplot as plt

sales_df = pd.DataFrame({
    "Month":["Jan","Feb","Mar","Apr","May"],
    "2025":[100,120,90,150,170],
    "2026":[110,140,130,180,200]
})

plt.plot(
    sales_df["Month"],sales_df["2025"],
    marker="o", linestyle="--",label="2025"
)

plt.plot(
    sales_df["Month"],sales_df["2026"],
    marker="s",label="2026"
)

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.grid()

plt.legend()


plt.show()