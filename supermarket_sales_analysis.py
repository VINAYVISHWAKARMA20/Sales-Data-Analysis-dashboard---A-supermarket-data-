"""Supermarket Sales Analysis
Run: python supermarket_sales_analysis.py
Keep SuperMarket_Sales_DATA.csv in the same folder. Charts are saved in ./charts
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parent
CHARTS = BASE / "charts"
CHARTS.mkdir(exist_ok=True)

# ---------- 1. Load and clean ----------
df = pd.read_csv(BASE / "SuperMarket_Sales_DATA.csv")
df = df.drop(columns=[c for c in df.columns if c.startswith("Unnamed")])

# Dates come as 01-05-19, 1/27/2019 and 2-24-2019 (all month-day-year)
d = df["Date"].str.replace("/", "-", regex=False)
short = pd.to_datetime(d, format="%m-%d-%y", errors="coerce")
long = pd.to_datetime(d, format="%m-%d-%Y", errors="coerce")
df["Date"] = short.fillna(long)
assert df["Date"].notna().all(), "Some dates could not be read"

df["Month"] = df["Date"].dt.strftime("%b")
df["Day"] = df["Date"].dt.day_name()
df["Hour"] = pd.to_datetime(df["Time"], format="%I:%M:%S %p").dt.hour
# The file shows 476.19%, the real margin is gross income / sales = 4.76%
df["gross margin percentage"] = df["gross income"] / df["Sales"] * 100

# ---------- 2. Summary ----------
print(f"Transactions   : {len(df)}")
print(f"Total sales    : {df['Sales'].sum():,.2f}")
print(f"Gross income   : {df['gross income'].sum():,.2f}")
print(f"Average bill   : {df['Sales'].mean():,.2f}")
print(f"Average rating : {df['Rating'].mean():.2f}")
print(f"Date range     : {df['Date'].min():%d %b %Y} to {df['Date'].max():%d %b %Y}")

for col in ["Product line", "City", "Month", "Day", "Hour", "Payment",
            "Customer type", "Gender"]:
    print(f"\nSales by {col}:")
    print(df.groupby(col)["Sales"].agg(["count", "sum", "mean"]).round(2))
print("\nAverage rating by product line:")
print(df.groupby("Product line")["Rating"].mean().round(2).sort_values())

# ---------- 3. Charts ----------
sns.set_theme(style="whitegrid")

def total(col):
    return df.groupby(col)["Sales"].sum()

def bar(ax, s, title, horizontal=False):
    if horizontal:
        ax.barh(s.index.astype(str), s.values, color="#2a6f97")
        ax.bar_label(ax.containers[0], fmt="{:,.0f}", padding=3, fontsize=8)
        ax.margins(x=0.18)
    else:
        ax.bar(s.index.astype(str), s.values, color="#2a6f97")
        ax.bar_label(ax.containers[0], fmt="{:,.0f}", fontsize=8)
        ax.margins(y=0.12)
    ax.set_title(title, fontweight="bold")

def save(fig, name):
    fig.tight_layout()
    fig.savefig(CHARTS / name, dpi=200)

# Figure 1: products and cities
fig1, ax = plt.subplots(1, 2, figsize=(11, 4))
bar(ax[0], total("Product line").sort_values(), "Sales by product line", True)
bar(ax[1], total("City").sort_values(ascending=False), "Sales by city")
save(fig1, "1_product_city.png")

# Figure 2: time patterns
fig2, ax = plt.subplots(1, 2, figsize=(11, 4))
bar(ax[0], total("Month").reindex(["Jan", "Feb", "Mar"]),
    "Sales by month (March is partial)")
hourly = total("Hour")
ax[1].plot(hourly.index, hourly.values, marker="o", color="#d1495b")
ax[1].set_xticks(hourly.index)
ax[1].set_title("Sales by hour of day", fontweight="bold")
ax[1].set_ylim(0)
save(fig2, "2_time.png")

# Figure 3: customers and payments
fig3, ax = plt.subplots(1, 3, figsize=(11, 3.8))
for a, col in zip(ax, ["Payment", "Customer type", "Gender"]):
    counts = df[col].value_counts()
    a.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90,
          colors=sns.color_palette("Set2"))
    a.set_title(f"Transactions by {col.lower()}", fontweight="bold")
save(fig3, "3_customers.png")

# Figure 4: ratings and correlation
fig4, ax = plt.subplots(1, 2, figsize=(11, 4.2))
sns.histplot(df["Rating"], bins=12, ax=ax[0], color="#2a6f97")
ax[0].set_title("Distribution of ratings", fontweight="bold")
corr = df[["Unit price", "Quantity", "Sales", "gross income", "Rating"]].corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1,
            ax=ax[1])
ax[1].set_title("Correlation between numeric columns", fontweight="bold")
save(fig4, "4_rating_correlation.png")

# Dataset images
def table_image(data, title, name, width=11):
    fig, ax = plt.subplots(figsize=(width, 0.42 * len(data) + 1))
    ax.axis("off")
    t = ax.table(cellText=data.values, colLabels=data.columns,
                 cellLoc="center", bbox=[0, 0, 1, 1])
    t.auto_set_font_size(False)
    t.set_fontsize(9)
    t.auto_set_column_width(range(len(data.columns)))
    for (r, _), cell in t.get_celld().items():
        if r == 0:
            cell.set_facecolor("#d9e8f1")
            cell.set_text_props(fontweight="bold")
    ax.set_title(title, fontweight="bold")
    save(fig, name)

raw = pd.read_csv(BASE / "SuperMarket_Sales_DATA.csv")
cols = ["Invoice ID", "City", "Customer type", "Product line", "Unit price",
        "Quantity", "Sales", "Date", "Payment", "Rating"]
table_image(raw[cols].head(8), "Dataset preview (first 8 rows, selected columns)",
            "0_dataset_preview.png", 13)
info = pd.DataFrame({"Column": raw.columns,
                     "Type": raw.dtypes.astype(str).values,
                     "Non-empty": raw.notna().sum().values,
                     "Unique": raw.nunique().values})
table_image(info, "Columns in the raw file", "0_dataset_columns.png", 9)

# Figure 5: weekday and product rating
fig5, ax = plt.subplots(1, 2, figsize=(11, 4))
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
        "Saturday", "Sunday"]
s = total("Day").reindex(days)
s.index = s.index.str[:3]
bar(ax[0], s, "Sales by day of week")
r = df.groupby("Product line")["Rating"].mean().sort_values()
ax[1].barh(r.index, r.values, color="#2a6f97")
ax[1].bar_label(ax[1].containers[0], fmt="%.2f", padding=3, fontsize=8)
ax[1].set_xlim(0, 8)
ax[1].set_title("Average rating by product line", fontweight="bold")
save(fig5, "5_day_rating.png")

print(f"\nCharts saved in: {CHARTS}")
plt.show()
