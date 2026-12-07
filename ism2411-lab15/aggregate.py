import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#1)Yes each chart has a clear title and labeled axes so someone could see the main point in 10
#seconds. The one thing I would change is the monthly chart since the months show as numbers. I
#would change them to month names.

#2)Region: South drove $605,455 in revenue which is 28.6% above the average region.
#Month: December was the peak month with revenue 26.5% above the average month.
#Order size: The mean order was $409.32 (182% higher than the median of $144.99) because a few large orders pull it up.

#3)The setup was the hardest part for me (the making the folders and installing packages).The code was easier once the setup worked.


#------Exercise 1------
# Which region brings in the most revenue?
df = pd.read_csv("data/clean_sales.csv")
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = region_revenue.iloc[0]
print(f"{top['region']} was the top region with ${top['revenue']:,.2f} in revenue.")

#------Exercise 2------
# How does revenue change from month to month?
df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg = monthly["revenue"].mean()
pct = (peak["revenue"] - avg) / avg * 100
print(f"Month {int(peak['month'])} was the peak month, {pct:.1f}% above the monthly average.")

#------Exercise 3------
#How big is a typical order and how are order sizes spread out?
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="steelblue")
plt.title("Order Size Distribution")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Median order size:", round(df["revenue"].median(), 2))
print("Mean order size:", round(df["revenue"].mean(), 2))

skew = df["revenue"].skew()
if skew > 0.5:
    print("The distribution is right-skewed, so a business analyst should use the median because a few very large orders pull the mean up.")
elif skew < -0.5:
    print("The distribution is left-skewed, so a business analyst should use the median because a few very small orders pull the mean down.")
else:
    print("The distribution is approximately symmetric, so a business analyst can use either the mean or the median.")

#------Exercise 4------
# Which product categories bring in the most revenue?
# A horizontal bar chart works best because the category names are long and I am comparing totals across categories.
category_revenue = df.groupby("product_category")["revenue"].sum().sort_values()

plt.figure(figsize=(8, 5))
plt.barh(category_revenue.index, category_revenue.values, color="steelblue")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

#------Exercise 5------
# Which region brings in the most revenue? 
plt.figure(figsize=(8, 5))
sns.barplot(data=region_revenue, x="region", y="revenue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q5_seaborn_region.png")
plt.close()
# Seaborn made the bar chart in one line and added its own colors and style while matplotlib needed more to look finished.

#------Exercise 6------
region_summary = df.groupby("region")["revenue"].agg(
    total_revenue="sum",
    order_count="count"
).reset_index()
region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print(region_summary)

most_orders = region_summary.loc[region_summary["order_count"].idxmax(), "region"]
highest_avg = region_summary.loc[region_summary["avg_order_value"].idxmax(), "region"]
print(most_orders, "has the most orders.")
print(highest_avg, "has the highest average order value.")
