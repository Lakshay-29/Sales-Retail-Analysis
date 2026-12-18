# 📊 Retail Sales & Customer Insights Analysis

An end-to-end **Data Analytics project using Python** to analyze retail sales data, identify business trends, evaluate profitability, and generate actionable business insights.

The project explores sales performance across product categories, customer segments, regions, and time periods. It also investigates the relationship between discounts and profitability to identify potential areas of business improvement.

---

## 🎯 Project Overview

Retail businesses generate large amounts of sales data, but understanding that data is essential for making better business decisions.

The objective of this project is to transform raw retail sales data into meaningful insights through data cleaning, exploratory data analysis (EDA), statistical calculations, and data visualization.

This project focuses on answering important business questions:

- Which product categories generate the highest revenue and profit?
- Which regions perform best in terms of sales?
- Which customer segments contribute the most profit?
- How do sales change over time?
- Which products and sub-categories generate losses?
- How are discounts associated with profitability?
- What business strategies can improve overall performance?

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| PyCharm | Development environment |

---

## 📁 Project Structure

```text
Retail-Sales-Analysis/
│
├── data/
│   ├── raw/
│   │   └── sales.csv
│   │
│   └── processed/
│       ├── cleaned_sales.csv
│       ├── category_analysis.csv
│       ├── region_analysis.csv
│       ├── segment_analysis.csv
│       ├── subcategory_analysis.csv
│       ├── yearly_sales.csv
│       ├── yearly_profit.csv
│       ├── monthly_sales_trend.csv
│       ├── top_10_products.csv
│       ├── top_10_customers.csv
│       ├── discount_analysis.csv
│       ├── loss_subcategories.csv
│       └── bottom_5_products.csv
│
├── visuals/
│   ├── sales_by_category.png
│   ├── profit_by_category.png
│   ├── sales_by_region.png
│   ├── monthly_sales_trend.png
│   ├── top_10_products.png
│   ├── top_10_customers.png
│   ├── discount_vs_profit.png
│   └── sales_by_segment.png
│
├── reports/
│   └── business_insights.txt
│
├── notebooks/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔍 Project Workflow

### 1. Data Loading
- Imported the retail sales dataset using Pandas.
- Inspected dataset dimensions, columns, and data types.
- Examined the initial records.

### 2. Data Cleaning
- Checked missing values.
- Identified duplicate records.
- Converted Order Date and Ship Date into datetime format.
- Created additional date-based features such as Year, Month, and Day Name.
- Saved the cleaned dataset.

### 3. Exploratory Data Analysis (EDA)
Analyzed sales and profit across:
- Product categories and sub-categories.
- Customer segments.
- Geographic regions.
- Yearly and monthly trends.
- Individual products and customers.

### 4. Business KPI Analysis
Calculated important business metrics:
- Total Revenue
- Total Profit
- Profit Margin
- Total Orders
- Total Customers
- Total Products
- Average Order Value
- Average Discount
- Loss-Making Records
- Average Shipping Duration

### 5. Data Visualization
Created eight visualizations using Matplotlib to understand business performance and identify patterns.

### 6. Result Export
Exported cleaned data and analytical results into CSV files for future use and reporting.

---

## 📈 Key Business Insights

The analysis produced the following findings from the dataset:

| Metric | Result |
|---|---:|
| Total Revenue | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Total Products | 1,862 |
| Average Order Value | $458.61 |
| Profit Margin | 12.47% |
| Average Discount | 15.62% |
| Loss-Making Records | 1,871 |
| Average Shipping Duration | 3.96 days |

### Important Findings

**1. Category Performance**
- Technology generated the highest sales and profit.
- Furniture generated substantial sales but comparatively low profit.

**2. Regional Performance**
- The West region recorded the highest sales.

**3. Customer Segment**
- The Consumer segment contributed the highest sales and profit.

**4. Product Performance**
- Canon imageCLASS 2200 Advanced Copier was the highest-selling product by sales value.
- Tables was the least profitable sub-category.

**5. Sales Trends**
- 2017 recorded the highest annual sales and profit.
- November generated the highest combined monthly sales across the four years.

**6. Discount and Profitability**
- Discount groups of 30% and above showed negative aggregate profit in this dataset.
- Higher discounts were associated with weaker profitability. This relationship does not establish that discounts alone caused the losses.

---

## 📊 Visualizations

The project includes the following charts:

| Visualization | Purpose |
|---|---|
| Sales by Category | Compare revenue across categories |
| Profit by Category | Compare category profitability |
| Sales by Region | Understand regional performance |
| Monthly Sales Trend | Identify sales patterns over time |
| Top 10 Products | Identify highest-selling products |
| Top 10 Customers | Identify valuable customers by sales |
| Discount vs Profit | Explore discount-profit relationships |
| Sales by Segment | Compare customer segment contributions |

---

## 💡 Business Recommendations

Based on the analysis:

1. Review discount policies for products and transactions with negative profitability.
2. Investigate the Tables sub-category to understand its high sales but negative profit.
3. Continue monitoring the Technology category due to its strong sales and profit performance.
4. Study the West region's sales performance to identify successful strategies.
5. Analyze customer purchasing behavior to improve retention and customer value.
6. Evaluate profitability alongside revenue when making business decisions.

---

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or above
- PyCharm or another Python IDE
- GitHub account (for accessing the repository)

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd Retail-Sales-Analysis
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Project

```bash
python main.py
```

The script performs data analysis, generates visualizations, exports analytical CSV files, and creates the business insights report.

---

## 📚 Skills Demonstrated

- Python Programming
- Data Cleaning and Preprocessing
- NumPy and Pandas
- Exploratory Data Analysis (EDA)
- Data Aggregation and Grouping
- Business KPI Calculation
- Data Visualization
- Trend Analysis
- Profitability Analysis
- Analytical Thinking
- Business Problem Solving

---

## 📂 Dataset

**Dataset:** Sample Superstore Sales Dataset

The dataset contains retail transaction information, including:
- Orders and shipping details
- Customer information
- Product categories
- Regional information
- Sales, quantity, discount, and profit

The dataset covers transactions from 2014 to 2017.

---

## 🚀 Future Improvements

- Build an interactive dashboard using Power BI or Streamlit.
- Add advanced customer segmentation using RFM analysis.
- Perform sales forecasting using Machine Learning.
- Develop predictive models for profitability analysis.
