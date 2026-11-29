import pandas as pd

# Load raw CRM data
df = pd.read_csv("data/raw/companies.csv")

# Create a working copy for transformation
clean_df = df.copy()

print("Original dataset:")
print(df.head())

print("\nWorking dataset:")
print(clean_df.head())