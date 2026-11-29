import pandas as pd

#Exercise 1
df = pd.read_csv("data/messy_sales.csv")
print(df.info())
print(df.isnull().sum())

"""
Data quality observations (update with exact values from.info() and .isnull().sum()):
1. ,,,
2. ,,,
3. ,,,
"""

#Exercise 2:
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)
print(df.columns.tolist())

#Exercise 3:
print("Shape before dropping essential-column rows:", df.shape)
df = df.dropna(subset=["order_id", "order_date"])
print("Shape after dropping essential-column rows:", df.shape)

#Fill numerical columns with mean and categorical columns with mode.
#(replace 'numerical_column' with actual column names from your dataset)
numeric_col = df.select_dtypes(include=['number']).columns
for col in numeric_col:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mean())
#Explain choices: dropping rows with missing essential information ensures that we only keep 
# complete records for analysis. Filling numerical columns with the mean helps to maintain the 
# overall distribution of the data, while filling categorical columns with the mode preserves the 
# most common category, which is often a reasonable assumption in the absence of specific information.

print(df.isnull().sum())

#Exercise 4:
df["order_date"] = pd.to_datetime(df["order_date"], errors='coerce')
#Fix numeric columns if any loaded as strings (e.g., unit_price, quantity_sold, revenue)
for col in ["unit_price", "quantity_sold", "revenue"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')
#Exercise 5:
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after dropping duplicates:", df.shape)
#Exercise 6:
print(df.describe())

"""
Suspicious statistics observations (update based on .descibe() output):
1. Negative revenue: Likely represents customer returns, refunds, or chargebacks rather than bad data-keep these rows because they reflect real money returned.
2. High max / mean vs. median gap (or extreme values): Could be caused by bulk orders, pricing/entry anomalies, or skewed high-ticket items.

Dropping quantity_sold == 9999: 9,999 is an obvious placeholder/data-entry error rather than a real order, so removing those rows prevents distorting totals and averages.
"""

if "quantity_sold" in df.columns:
    df = df[df["quantity_sold"] != 9999]

#Exercise 7:
df.to_csv("data/clean_sales.csv", index=False)

reloaded_basic = pd.read_csv("data/clean_sales.csv")
print("Reloaded with parse_dates:")
print(reloaded_basic.info())