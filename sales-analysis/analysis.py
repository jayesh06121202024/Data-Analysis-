import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# ---------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------
df = pd.read_csv("data/sales.csv")
print("Shape:", df.shape)
print(df.head())
print(df.info())

# ---------------------------------------------------------
# 2. Clean data
# ---------------------------------------------------------
print("\nMissing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Profit"] = df["Profit"].fillna(df["Profit"].median())

print("\nAfter cleaning -> Shape:", df.shape)

# ---------------------------------------------------------
# 3. Analysis
# ---------------------------------------------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
avg_order_value = df["Sales"].mean()
profit_margin = (total_profit / total_sales) * 100

print(f"\nTotal Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Avg Order Value: ${avg_order_value:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")

monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()
sales_by_region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
sales_by_category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)
profit_by_category = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

# ---------------------------------------------------------
# 4. Visualizations (saved to charts/)
# ---------------------------------------------------------
plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="line", marker="o", color="royalblue")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.tight_layout()
plt.savefig("charts/monthly_sales_trend.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=sales_by_region.values, y=sales_by_region.index, hue=sales_by_region.index, palette="Blues_d", legend=False)
plt.title("Total Sales by Region")
plt.xlabel("Sales ($)")
plt.tight_layout()
plt.savefig("charts/sales_by_region.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=sales_by_category.values, y=sales_by_category.index, hue=sales_by_category.index, palette="Greens_d", legend=False)
plt.title("Total Sales by Category")
plt.xlabel("Sales ($)")
plt.tight_layout()
plt.savefig("charts/sales_by_category.png")
plt.close()

plt.figure(figsize=(9, 6))
sns.barplot(x=top_products.values, y=top_products.index, hue=top_products.index, palette="Oranges_d", legend=False)
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales ($)")
plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=profit_by_category.values, y=profit_by_category.index, hue=profit_by_category.index, palette="Purples_d", legend=False)
plt.title("Total Profit by Category")
plt.xlabel("Profit ($)")
plt.tight_layout()
plt.savefig("charts/profit_by_category.png")
plt.close()

print("\nCharts saved to charts/ folder.")

# ---------------------------------------------------------
# 5. Export summary
# ---------------------------------------------------------
summary = pd.DataFrame({
    "Metric": ["Total Sales", "Total Profit", "Avg Order Value", "Profit Margin (%)"],
    "Value": [total_sales, total_profit, avg_order_value, profit_margin]
})
summary.to_csv("summary_report.csv", index=False)
print("Summary report saved as summary_report.csv")
