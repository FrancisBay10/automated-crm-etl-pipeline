import pandas as pd

df = pd.read_csv("data/raw/companies.csv")

print("First 5 records:")
print(df.head())

print("\nLast 5 records:")
print(df.tail())

print("\nDataset shape:")
print(df.shape)

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

print("\nTotal duplicate records:")
print(df.duplicated().sum())

print("\nDuplicate company names:")
print(df.duplicated(subset=['company_name']).sum())

print("\nNormalized duplicate company names:")
print(df["company_name"].str.strip().str.lower().duplicated().sum())

print("\nRevenue converted to numeric:")
print(pd.to_numeric(df["revenue"], errors='coerce'))

numeric_revenue = pd.to_numeric(df["revenue"], errors='coerce')
print("\nInvalid revenue values: ")
print((numeric_revenue.isnull() & df["revenue"].notnull()).sum())

# Negative revenue detection
negative_revenue = df[
    pd.to_numeric(df["revenue"], errors="coerce") < 0
]

print("\nNegative revenue values:")
print(len(negative_revenue))

print(negative_revenue)

# Date validation
converted_dates = pd.to_datetime(
    df["created_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

print("\nConverted dates:")
print(converted_dates)

# Detect invalid dates
invalid_dates = df[
    converted_dates.isna() &
    df["created_date"].notna()
]

print("\nInvalid date values:")
print(len(invalid_dates))

print(invalid_dates)

# Approved industry values
valid_industries = [
    "finance",
    "investment",
    "technology",
    "healthcare"
]

# Detect invalid industries
invalid_industries = df[
    ~df["industry"].str.strip().str.lower().isin(valid_industries)
    & df["industry"].notna()
]

print("\nInvalid industry values:")
print(len(invalid_industries))
print(invalid_industries)

# Data quality summary
quality_summary = {
    "Total Records": len(df),
    "Missing Company Names": df["company_name"].isna().sum(),
    "Missing Revenue Values": df["revenue"].isna().sum(),
    "Negative Revenue Values": len(negative_revenue),
    "Invalid Date Values": len(invalid_dates),
    "Invalid Industry Values": len(invalid_industries)
}

print("\nData Quality Summary:")
print(quality_summary)

# Convert quality summary into a DataFrame
quality_report = pd.DataFrame(
    quality_summary.items(),
    columns=["Metric", "Count"]
)

print("\nData Quality Report:")
print(quality_report)

# Export data quality report
quality_report.to_csv(
    "reports/data_quality_report.csv",
    index=False
)

print("\nData quality report exported successfully!")