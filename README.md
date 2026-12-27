# 🛒 Supermarket Sales Analysis

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-3.0-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0)

> Cleaning and visualizing 1,000 supermarket transactions (January to March 2019) to see what sells, when customers shop and how they pay.

## 📑 Contents

1. [Introduction](#introduction)
2. [Objectives](#objectives)
3. [Dataset](#dataset)
4. [Tech stack](#tech-stack)
5. [Workflow](#workflow)
6. [Data cleaning](#data-cleaning)
7. [Analysis and insights](#insights)
8. [Recommendations](#recommendations)
9. [Run the project](#run)
10. [Limitations and future scope](#limitations)

<a id="introduction"></a>
## 📖 Introduction

Every supermarket bill records what was bought, where, when, how it was paid and how satisfied the customer was. On their own, a thousand such rows are hard to read. Data analysis turns them into patterns that can guide decisions on stock, staffing and promotions.

This project takes a raw sales file through a complete beginner-friendly workflow: inspecting it, cleaning it, creating new features, summarising it and visualizing it with Python.

<a id="objectives"></a>
## 🎯 Objectives

- Find the product lines and cities with the highest sales.
- Study how sales change by month, weekday and hour.
- Compare payment methods, customer types and genders.
- Examine customer ratings.
- Check how price, quantity, sales, income and rating relate to each other.

<a id="dataset"></a>
## 🗂️ Dataset

`SuperMarket_Sales_DATA.csv` holds **1,000 invoices** and **19 columns**, of which 17 are useful.

![First rows of the dataset](charts/0_dataset_preview.png)

![Column types and counts](charts/0_dataset_columns.png)

| Column | Meaning |
|---|---|
| Invoice ID | Unique bill number |
| Branch, City | Alex (Yangon), Cairo (Mandalay), Giza (Naypyitaw) |
| Customer type | Member or Normal |
| Gender | Female or Male |
| Product line | One of six product categories |
| Unit price, Quantity | Price per item and number bought |
| Tax 5%, Sales | Tax and final bill including tax |
| Date, Time | When the purchase happened |
| Payment | Cash, Ewallet or Credit card |
| cogs | Cost of goods sold |
| gross margin percentage, gross income | Margin and earnings |
| Rating | Customer rating out of 10 |

<a id="tech-stack"></a>
## 🧰 Tech stack

| Tool | Role |
|---|---|
| Python | Programming language |
| pandas | Loading, cleaning and grouping |
| Matplotlib | Charts and table images |
| Seaborn | Styling, histogram and heatmap |
| pathlib | File paths |

<a id="workflow"></a>
## 🔄 Workflow

```mermaid
flowchart LR
    A[Load CSV] --> B[Clean] --> C[Create features] --> D[Summarise] --> E[Visualize] --> F[Insights]
```

<a id="data-cleaning"></a>
## 🧹 Data cleaning

| Problem found | Fix applied | Why it matters |
|---|---|---|
| Two `Unnamed` columns, empty or nearly empty | Dropped | They have no label or clear meaning |
| Three date styles | Converted to one date type | Needed for monthly and weekday analysis |
| Gross margin shown as 476.19% | Recalculated as 4.76% | The stored value is wrong |

New features created: **Month**, **Day** and **Hour**.

<a id="insights"></a>
## 📊 Analysis and insights

### 📌 Highlights

| Metric | Value |
|---|---:|
| Total sales (incl. tax) | 322,966.75 |
| Gross income | 15,379.37 |
| Average bill | 322.97 |
| Average rating | 6.97 / 10 |

- 🥇 **Top product line:** Food and beverages
- 🏙️ **Top city:** Naypyitaw
- ⏰ **Busiest hour by sales:** 7 PM
- 💳 **Payments:** Ewallet, Cash and Credit card are used almost equally
- 👥 **Members** have a higher average bill than normal customers

### Product lines and cities
![Product lines and cities](charts/1_product_city.png)

**Insight:** Food and beverages leads with 56,144.84 and Health and beauty is lowest at 49,193.74. The six lines are fairly close. Naypyitaw has the highest sales despite the fewest bills, because its average bill is the largest (337.10).

### Monthly and hourly trend
![Monthly and hourly trend](charts/2_time.png)

**Insight:** January is the strongest month (116,291.87) and February the lowest (97,219.37). February has fewer days, and March data ends on 30 March. Sales peak at 7 PM (39,699.51), followed by 1 PM.

### Weekdays and product ratings
![Weekdays and product ratings](charts/5_day_rating.png)

**Insight:** Saturday has the highest sales (56,120.81) and Monday the lowest (37,899.08). Average ratings are close, from 6.84 (Home and lifestyle) to 7.11 (Food and beverages).

### Customers and payments
![Customers and payments](charts/3_customers.png)

**Insight:** Payment methods are nearly equal. Members make 56.5% of bills and female customers 57.1%. Both groups also have higher average bills: 335.74 for members against 306.37, and 340.93 for women against 299.06 for men.

### Ratings and correlation
![Ratings and correlation](charts/4_rating_correlation.png)

**Insight:** Sales rise with quantity and unit price. Gross income is a fixed share of sales, so they move together exactly. Rating shows almost no linear relationship with the other values.

<a id="recommendations"></a>
## 💡 Recommendations

- Plan staff and stock around the 1 PM and 7 PM peaks and Saturdays.
- Test weekday offers to lift Monday sales.
- Promote membership. The higher member bill is an association, not proof that membership causes more spending.
- Review the Health and beauty range.

<a id="run"></a>
## 🚀 Getting started

**1. Install the libraries**

```bash
pip install -r requirements.txt
```

**2. Keep the dataset next to the script**, then run:

```bash
python supermarket_sales_analysis.py
```

The summary prints in the terminal, and the charts are saved in `charts/`.

## 📁 Project structure

```text
.
├── README.md
├── requirements.txt
├── supermarket_sales_analysis.py
├── SuperMarket_Sales_DATA.csv
├── Supermarket_Sales_Report.docx
└── charts/
    ├── 0_dataset_preview.png
    ├── 0_dataset_columns.png
    ├── 1_product_city.png
    ├── 2_time.png
    ├── 3_customers.png
    ├── 4_rating_correlation.png
    └── 5_day_rating.png
```

<a id="limitations"></a>
## ⚠️ Limitations

- Only three months of data, so yearly seasons can't be studied.
- Differences between groups were not tested for statistical significance.

## 🔮 Future scope

- Interactive dashboard
- Sales forecasting with more months of data
