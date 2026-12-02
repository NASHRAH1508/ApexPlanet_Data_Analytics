
import pandas as pd

# Load Excel dataset
file_path = "online_retail_II.xlsx"

df_2009 = pd.read_excel(
    file_path,
    sheet_name="Year 2009-2010"
)

df_2010 = pd.read_excel(
    file_path,
    sheet_name="Year 2010-2011"
)

# Combine both sheets
df = pd.concat(
    [df_2009, df_2010],
    ignore_index=True
)

# Remove duplicate records
df_cleaned = df.drop_duplicates().copy()

# Remove missing product descriptions
df_cleaned = df_cleaned.dropna(
    subset=["Description"]
)

# Remove zero or negative prices
df_cleaned = df_cleaned[
    df_cleaned["Price"] > 0
]

# Remove zero quantities
df_cleaned = df_cleaned[
    df_cleaned["Quantity"] != 0
]

# Create Total Sales column
df_cleaned["TotalSales"] = (
    df_cleaned["Quantity"] * df_cleaned["Price"]
)

# Save cleaned dataset
df_cleaned.to_csv(
    "online_retail_cleaned.csv",
    index=False
)

print("Data cleaning completed successfully!")
print("Original records:", len(df))
print("Cleaned records:", len(df_cleaned))
