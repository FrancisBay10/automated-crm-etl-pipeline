import pandas as pd

# Load raw CRM data
df = pd.read_csv("data/raw/companies.csv")

# Create a working copy for transformation
clean_df = df.copy()

print("Original dataset:")
print(df.head())

print("\nWorking dataset:")
print(clean_df.head())

# Standardize text columns
clean_df["company_name"] = clean_df["company_name"].str.strip().str.upper()

clean_df["industry"] = clean_df["industry"].str.strip().str.title()

clean_df["country"] = clean_df["country"].str.strip().str.title()

print("Standardized company records:")
print(clean_df.head())

# Convert revenue to numeric
clean_df["revenue"] = pd.to_numeric(clean_df["revenue"], errors="coerce")

# Check data types
print("\nData types after conversion:")
print(clean_df.dtypes)

# Handle missing company names
clean_df = clean_df.dropna(subset=["company_name"])

# Handle missing industry and country
clean_df["industry"] = clean_df["industry"].fillna("Unknown")
clean_df["country"] = clean_df["country"].fillna("Unknown")

# Check remaining missing values
print("\nRemaining missing values:")
print(clean_df.isnull().sum())

# Invalid revenue treatment

invalid_revenue = clean_df[clean_df["revenue"] < 0].copy()

clean_df = clean_df[clean_df["revenue"] >= 0].copy()

print("\nInvalid revenue records:")
print(invalid_revenue)

print("\nTotal invalid records removed:")
print(len(invalid_revenue))

# Add rejection reason
invalid_revenue["rejection_reason"] = "Negative revenue"

# Export rejected records
invalid_revenue.to_csv(
    "data/quarantine/rejected_companies.csv",
    index=False
)

print("\nRejected records successfully exported.")

# Data transformation summary

total_records = len(df)
cleaned_records = len(clean_df)
rejected_records = len(invalid_revenue)

print("\n===== DATA TRANSFORMATION SUMMARY =====")
print(f"Total source records: {total_records}")
print(f"Total cleaned records: {cleaned_records}")
print(f"Negative revenue records: {rejected_records}")
print(f"Total records removed: {total_records - cleaned_records}")

# Create transformation report

transformation_report = {
    "total_source_records": total_records,
    "total_cleaned_records": cleaned_records,
    "negative_revenue_records": rejected_records,
    "total_removed_records": total_records - cleaned_records
}

# Convert dictionary into a DataFrame

report_df = pd.DataFrame([transformation_report])

# Export transformation report

report_df.to_csv(
    "reports/transformation_summary.csv",
    index=False
)

print("\nTransformation report successfully exported.")