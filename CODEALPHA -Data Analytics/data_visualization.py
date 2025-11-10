
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Sample Raw Data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [2500, 3000, 2800, 3500, 4000, 4200],
    "Profit": [500, 700, 600, 800, 900, 950]
}

df = pd.DataFrame(data)

# Step 2: Line Chart using Matplotlib
plt.figure(figsize=(8,5))
plt.plot(df["Month"], df["Sales"], marker='o', color='blue', label="Sales")
plt.plot(df["Month"], df["Profit"], marker='s', color='green', label="Profit")
plt.title("Monthly Sales and Profit")
plt.xlabel("Month")
plt.ylabel("Amount ($)")
plt.legend()
plt.grid(True)
plt.show()

# Step 3: Bar Chart using Seaborn
plt.figure(figsize=(8,5))
sns.barplot(x="Month", y="Sales", data=df, palette="Blues_d")
plt.title("Monthly Sales")
plt.ylabel("Sales ($)")
plt.show()

# Step 4: Heatmap using Seaborn
plt.figure(figsize=(6,4))
sns.heatmap(df[["Sales","Profit"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap: Sales vs Profit")
plt.show()
