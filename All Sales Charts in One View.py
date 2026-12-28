import matplotlib.pyplot as plt
import pandas as pd

# ১. নমুনা ডাটা
data = {
    "Month": ["Jan", "Feb", "Mar", "April", "May"],
    "Sales": [10000, 20000, 3000, 50000, 51000],
}
df = pd.DataFrame(data)

print(df)

# ২. ২ সারি × ৩ কলাম = ৬টি চার্ট এক উইন্ডোতে
fig, axes = plt.subplots(2, 3, figsize=(16, 9))

# ১) Line Chart
axes[0, 0].plot(df["Month"], df["Sales"], marker="o")
axes[0, 0].set_title("Line Chart")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Sales (BDT)")
axes[0, 0].grid(True)

# ২) Bar Chart
axes[0, 1].bar(df["Month"], df["Sales"])
axes[0, 1].set_title("Bar Chart")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Sales (BDT)")
axes[0, 1].grid(axis="y")

# ৩) Horizontal Bar Chart
axes[0, 2].barh(df["Month"], df["Sales"])
axes[0, 2].set_title("Horizontal Bar Chart")
axes[0, 2].set_xlabel("Sales (BDT)")
axes[0, 2].set_ylabel("Month")

# ৪) Scatter Plot
axes[1, 0].scatter(df["Month"], df["Sales"])
axes[1, 0].set_title("Scatter Plot")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("Sales (BDT)")
axes[1, 0].grid(True)

# ৫) Area Chart
axes[1, 1].fill_between(df["Month"], df["Sales"], alpha=0.4)
axes[1, 1].plot(df["Month"], df["Sales"], marker="o")
axes[1, 1].set_title("Area Chart")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Sales (BDT)")

# ৬) Pie Chart
axes[1, 2].pie(df["Sales"], labels=df["Month"], autopct="%1.1f%%", startangle=90)
axes[1, 2].set_title("Pie Chart")

plt.suptitle("All Sales Charts in One View", fontsize=16)
plt.tight_layout()
plt.savefig("all_6_charts_together.png", dpi=300)
plt.show()