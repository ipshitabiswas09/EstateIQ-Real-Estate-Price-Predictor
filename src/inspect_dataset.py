
import pandas as pd

# Load the real estate dataset
file_path = "dataset/raw/Real Estate Data V21.csv"

df = pd.read_csv(file_path)

# Display basic information
print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DATA TYPES ---")
print(df.dtypes)

# Check available cities
print("\n--- CITY DISTRIBUTION ---")

df["City"] = df["Location"].str.split(",").str[-1].str.strip()

print(df["City"].value_counts())

print("\n--- UNIQUE CITIES ---")
print(df["City"].unique())

print("\n--- SAMPLE PROPERTY PRICES ---")
print(df["Price"].head(15).to_string(index=False))

print("\n--- SAMPLE PROPERTY AREAS ---")
print(df["Total_Area"].head(15).to_string(index=False))

print("\n--- PROPERTY TYPES ---")
print(df["Property Title"].head(10).to_string(index=False))
