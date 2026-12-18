import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "data" / "raw" / "sales.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("Dataset loaded successfully!")
print("First 5 rows:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

print("\nNumber of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())


#Data Cleaning
# Check duplicate rows
print("Duplicate rows:", df.duplicated().sum())

# Check duplicate Row IDs
print("Duplicate Row IDs:", df["Row ID"].duplicated().sum())


#DATE COLUMNS
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print(df[["Order Date", "Ship Date"]].dtypes)


# Extract date components

df["Year"] = df["Order Date"].dt.year

df["Month"] = df["Order Date"].dt.month

df["Month Name"] = df["Order Date"].dt.month_name()

df["Day"] = df["Order Date"].dt.day

df["Day Name"] = df["Order Date"].dt.day_name()

print(df[["Order Date", "Year", "Month", "Month Name", "Day", "Day Name"]].head())

#SAVING CLEANSED DATA
output_path = BASE_DIR / "data" / "processed" / "cleaned_sales.csv"

df.to_csv(output_path, index=False)

print("Cleaned dataset saved successfully!")


# PHASE 4: EXPLORATORY DATA ANALYSIS

print("\n========== BUSINESS OVERVIEW ==========")

# Total Sales
total_sales = df["Sales"].sum()

# Total Profit
total_profit = df["Profit"].sum()

# Total Orders
total_orders = df["Order ID"].nunique()

# Total Customers
total_customers = df["Customer ID"].nunique()

# Total Products
total_products = df["Product ID"].nunique()

# Average Order Value
order_sales = df.groupby("Order ID")["Sales"].sum()
average_order_value = order_sales.mean()

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Products:", total_products)
print("Average Order Value:", round(average_order_value, 2))

# SALES AND PROFIT BY CATEGORY

print("\n========== CATEGORY ANALYSIS ==========")

category_analysis = df.groupby("Category")[["Sales", "Profit"]].sum()

print(category_analysis)

print("\nCategory with Highest Sales:")
print(category_analysis["Sales"].idxmax())

print("\nCategory with Highest Profit:")
print(category_analysis["Profit"].idxmax())

# CUSTOMER SEGMENT ANALYSIS

print("\n========== CUSTOMER SEGMENT ANALYSIS ==========")

segment_analysis = df.groupby("Segment")[["Sales", "Profit"]].sum()

print(segment_analysis)

print("\nSegment with Highest Sales:")
print(segment_analysis["Sales"].idxmax())

print("\nSegment with Highest Profit:")
print(segment_analysis["Profit"].idxmax())

# SUB-CATEGORY ANALYSIS

print("\n========== SUB-CATEGORY ANALYSIS ==========")

subcategory_analysis = df.groupby("Sub-Category")[["Sales", "Profit"]].sum()

print(subcategory_analysis.sort_values(by="Sales", ascending=False))

print("\nTop 5 Sub-Categories by Sales:")
print(subcategory_analysis.sort_values(by="Sales", ascending=False).head(5))

print("\nBottom 5 Sub-Categories by Profit:")
print(subcategory_analysis.sort_values(by="Profit").head(5))


# YEAR-WISE SALES ANALYSIS

print("\n========== YEAR-WISE SALES ANALYSIS ==========")

yearly_sales = df.groupby("Year")["Sales"].sum()

print(yearly_sales)

print("\nYear with Highest Sales:")
print(yearly_sales.idxmax())


# MONTH-WISE SALES ANALYSIS

print("\n========== MONTH-WISE SALES ANALYSIS ==========")

monthly_sales = df.groupby("Month Name")["Sales"].sum()

print(monthly_sales.sort_values(ascending=False))

print("\nMonth with Highest Sales:")
print(monthly_sales.idxmax())


# MONTHLY SALES TREND

print("\n========== MONTHLY SALES TREND ==========")

monthly_trend = df.groupby(["Year", "Month"])["Sales"].sum()

print(monthly_trend)

# YEAR-WISE PROFIT ANALYSIS

print("\n========== YEAR-WISE PROFIT ANALYSIS ==========")

yearly_profit = df.groupby("Year")["Profit"].sum()

print(yearly_profit)

print("\nYear with Highest Profit:")
print(yearly_profit.idxmax())

# VISUALIZATION 1: SALES BY CATEGORY

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))

plt.bar(category_sales.index, category_sales.values)

plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "sales_by_category.png")

plt.show()


# VISUALIZATION 2: PROFIT BY CATEGORY

category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8, 5))

plt.bar(category_profit.index, category_profit.values)

plt.title("Total Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.axhline(y=0, color="black")

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "profit_by_category.png")

plt.show()



# VISUALIZATION 3: SALES BY REGION

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))

plt.bar(region_sales.index, region_sales.values)

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "sales_by_region.png")

plt.show()


# VISUALIZATION 4: MONTHLY SALES TREND

monthly_sales = df.groupby(["Year", "Month"])["Sales"].sum()

# Create a proper date index
monthly_sales.index = pd.to_datetime(
    monthly_sales.index.map(lambda x: f"{x[0]}-{x[1]}-01")
)

plt.figure(figsize=(12, 5))

plt.plot(monthly_sales.index, monthly_sales.values, marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "monthly_sales_trend.png")

plt.show()



# VISUALIZATION 5: TOP 10 PRODUCTS BY SALES

top_products = df.groupby("Product Name")["Sales"].sum()

top_products = top_products.sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))

plt.barh(top_products.index, top_products.values)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "top_10_products.png")

plt.show()


# VISUALIZATION 6: TOP 10 CUSTOMERS BY SALES

top_customers = df.groupby("Customer Name")["Sales"].sum()

top_customers = top_customers.sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))

plt.barh(top_customers.index, top_customers.values)

plt.title("Top 10 Customers by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Customer Name")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "top_10_customers.png")

plt.show()


# VISUALIZATION 7: DISCOUNT VS PROFIT

plt.figure(figsize=(10, 6))

plt.scatter(df["Discount"], df["Profit"], alpha=0.5)

plt.title("Discount vs Profit Analysis")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.axhline(y=0, color="red", linestyle="--")

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "discount_vs_profit.png")

plt.show()


# VISUALIZATION 8: SALES BY CUSTOMER SEGMENT

segment_sales = df.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(8, 6))

plt.pie(
    segment_sales.values,
    labels=segment_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Customer Segment")

plt.tight_layout()

plt.savefig(BASE_DIR / "visuals" / "sales_by_segment.png")

plt.show()

# PHASE 6: BUSINESS KPI ANALYSIS

print("\n========== BUSINESS KPI ANALYSIS ==========")

# Total Revenue
total_revenue = df["Sales"].sum()

# Total Profit
total_profit = df["Profit"].sum()

# Overall Profit Margin
profit_margin = (total_profit / total_revenue) * 100

# Average Discount
average_discount = df["Discount"].mean() * 100

# Loss-Making Sales Records
loss_records = (df["Profit"] < 0).sum()

# Average Shipping Days
shipping_days = (df["Ship Date"] - df["Order Date"]).dt.days
average_shipping_days = shipping_days.mean()

print("Total Revenue:", round(total_revenue, 2))
print("Total Profit:", round(total_profit, 2))
print("Profit Margin:", round(profit_margin, 2), "%")
print("Average Discount:", round(average_discount, 2), "%")
print("Loss-Making Records:", loss_records)
print("Average Shipping Days:", round(average_shipping_days, 2))

# BOTTOM 5 PRODUCTS BY PROFIT

print("\n========== BOTTOM 5 PRODUCTS BY PROFIT ==========")

product_profit = df.groupby("Product Name")["Profit"].sum()

bottom_products = product_profit.sort_values().head(5)

print(bottom_products)


# BOTTOM 5 PRODUCTS BY PROFIT

print("\n========== BOTTOM 5 PRODUCTS BY PROFIT ==========")

product_profit = df.groupby("Product Name")["Profit"].sum()

bottom_products = product_profit.sort_values().head(5)

print(bottom_products)

# DISCOUNT AND LOSS ANALYSIS

print("\n========== DISCOUNT AND LOSS ANALYSIS ==========")

discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Records=("Profit", "count")
)

print(discount_analysis)


# BUSINESS INSIGHTS SUMMARY

print("\n========== BUSINESS INSIGHTS SUMMARY ==========")

# Best performing category
best_category = df.groupby("Category")["Sales"].sum().idxmax()

# Most profitable category
profitable_category = df.groupby("Category")["Profit"].sum().idxmax()

# Best performing region
best_region = df.groupby("Region")["Sales"].sum().idxmax()

# Most profitable customer segment
best_segment = df.groupby("Segment")["Profit"].sum().idxmax()

# Highest selling product
best_product = df.groupby("Product Name")["Sales"].sum().idxmax()

# Least profitable sub-category
worst_subcategory = df.groupby("Sub-Category")["Profit"].sum().idxmin()

print("Best Sales Category:", best_category)
print("Most Profitable Category:", profitable_category)
print("Best Sales Region:", best_region)
print("Most Profitable Segment:", best_segment)
print("Highest Selling Product:", best_product)
print("Least Profitable Sub-Category:", worst_subcategory)


# ==================================================
# PHASE 7: EXPORT ANALYSIS RESULTS
# ==================================================

print("\n========== EXPORTING ANALYSIS RESULTS ==========")

# 1. Category Analysis
category_analysis = df.groupby("Category")[["Sales", "Profit"]].sum()
category_analysis.to_csv(
    BASE_DIR / "data" / "processed" / "category_analysis.csv"
)

# 2. Region Analysis
region_analysis = df.groupby("Region")[["Sales", "Profit"]].sum()
region_analysis.to_csv(
    BASE_DIR / "data" / "processed" / "region_analysis.csv"
)

# 3. Customer Segment Analysis
segment_analysis = df.groupby("Segment")[["Sales", "Profit"]].sum()
segment_analysis.to_csv(
    BASE_DIR / "data" / "processed" / "segment_analysis.csv"
)

# 4. Sub-Category Analysis
subcategory_analysis = df.groupby("Sub-Category")[["Sales", "Profit"]].sum()
subcategory_analysis.to_csv(
    BASE_DIR / "data" / "processed" / "subcategory_analysis.csv"
)

# 5. Yearly Sales
yearly_sales = df.groupby("Year")["Sales"].sum()
yearly_sales.to_csv(
    BASE_DIR / "data" / "processed" / "yearly_sales.csv"
)

# 6. Yearly Profit
yearly_profit = df.groupby("Year")["Profit"].sum()
yearly_profit.to_csv(
    BASE_DIR / "data" / "processed" / "yearly_profit.csv"
)

# 7. Monthly Sales Trend
monthly_sales_export = df.groupby(["Year", "Month"])["Sales"].sum()
monthly_sales_export.to_csv(
    BASE_DIR / "data" / "processed" / "monthly_sales_trend.csv"
)

# 8. Top 10 Products
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(
    ascending=False
).head(10)

top_products.to_csv(
    BASE_DIR / "data" / "processed" / "top_10_products.csv"
)

# 9. Top 10 Customers
top_customers = df.groupby("Customer Name")["Sales"].sum().sort_values(
    ascending=False
).head(10)

top_customers.to_csv(
    BASE_DIR / "data" / "processed" / "top_10_customers.csv"
)

# 10. Discount Analysis
discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Records=("Profit", "count")
)

discount_analysis.to_csv(
    BASE_DIR / "data" / "processed" / "discount_analysis.csv"
)

# 11. Loss-Making Sub-Categories
loss_subcategories = subcategory_analysis[
    subcategory_analysis["Profit"] < 0
]

loss_subcategories.to_csv(
    BASE_DIR / "data" / "processed" / "loss_subcategories.csv"
)

# 12. Bottom 5 Products by Profit
bottom_products = df.groupby("Product Name")["Profit"].sum().sort_values().head(5)

bottom_products.to_csv(
    BASE_DIR / "data" / "processed" / "bottom_5_products.csv"
)

print("\nAll analysis files exported successfully!")
print("Check the data/processed folder.")


# ==================================================
# PHASE 8: GENERATE BUSINESS INSIGHTS REPORT
# ==================================================

print("\n========== GENERATING BUSINESS REPORT ==========")

# Create reports folder if it does not exist
reports_dir = BASE_DIR / "reports"
reports_dir.mkdir(parents=True, exist_ok=True)

# Calculate business insights
best_category = category_analysis["Sales"].idxmax()
profitable_category = category_analysis["Profit"].idxmax()
best_region = region_analysis["Sales"].idxmax()
best_segment = segment_analysis["Profit"].idxmax()
best_product = df.groupby("Product Name")["Sales"].sum().idxmax()
worst_subcategory = subcategory_analysis["Profit"].idxmin()

# Prepare report content
report = f"""
============================================================
          RETAIL SALES & CUSTOMER INSIGHTS ANALYSIS
                    BUSINESS INSIGHTS REPORT
============================================================

1. PROJECT OVERVIEW

This project analyzes retail sales data to understand business
performance, customer segments, product performance, regional
sales, profitability and discount patterns.

Dataset: Sample Superstore Sales
Total Records: {len(df)}
Total Columns: {len(df.columns)}
Analysis Period: {df["Year"].min()} - {df["Year"].max()}


2. KEY PERFORMANCE INDICATORS

Total Revenue: ${total_revenue:,.2f}
Total Profit: ${total_profit:,.2f}
Total Orders: {total_orders:,}
Total Customers: {total_customers:,}
Total Products: {total_products:,}
Average Order Value: ${average_order_value:,.2f}
Profit Margin: {profit_margin:.2f}%
Average Discount: {average_discount:.2f}%
Loss-Making Records: {loss_records:,}
Average Shipping Duration: {average_shipping_days:.2f} days


3. CATEGORY PERFORMANCE

Best Sales Category: {best_category}
Most Profitable Category: {profitable_category}

Technology generated the highest sales and profit.
Furniture generated comparatively low profit despite
substantial sales.


4. CUSTOMER SEGMENT ANALYSIS

Most Profitable Segment: {best_segment}

The Consumer segment generated the highest sales and profit
among the three customer segments.


5. REGIONAL PERFORMANCE

Highest Sales Region: {best_region}

The West region generated the highest total sales.


6. PRODUCT PERFORMANCE

Highest Selling Product: {best_product}

Least Profitable Sub-Category: {worst_subcategory}

Tables, Bookcases and Supplies recorded negative
aggregate profit in the dataset.


7. TIME-BASED ANALYSIS

Highest Sales Year: {yearly_sales.idxmax()}
Highest Sales Month (across all years):
{df.groupby("Month")["Sales"].sum().idxmax()}

Sales and profit reached their highest annual totals in 2017.


8. DISCOUNT ANALYSIS

Higher discount groups, particularly 30% and above,
showed negative aggregate profit in this dataset.

This indicates an association between higher discounts
and lower profitability. It does not prove that discounts
alone caused the losses.


9. BUSINESS RECOMMENDATIONS

1. Review pricing and discount policies for products
   with negative profitability.

2. Investigate the Tables sub-category to understand
   its high sales but negative profit.

3. Continue monitoring the Technology category because
   it performs strongly in sales and profit.

4. Study the successful sales strategies in the West region.

5. Analyze customer purchasing patterns to improve
   customer retention and sales.

6. Monitor profit margins along with revenue when
   evaluating business performance.


10. CONCLUSION

The analysis provides useful insights into retail sales,
profitability, customer segments, regional performance
and discount patterns.

The findings can help management identify profitable
areas, investigate loss-making products and make
data-driven business decisions.


============================================================
                    END OF REPORT
============================================================
"""

# Save report
report_path = reports_dir / "business_insights.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(report)

print("Business report generated successfully!")
print("Report saved at:", report_path)