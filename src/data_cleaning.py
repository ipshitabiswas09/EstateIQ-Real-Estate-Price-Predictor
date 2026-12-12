
import pandas as pd
import re

# Load original dataset
file_path = "dataset/raw/Real Estate Data V21.csv"
df = pd.read_csv(file_path)

# Convert property price into lakhs

def convert_price(value):
    value = str(value).replace("₹", "").replace(",", "").strip()

    try:
        if value.lower().endswith("cr"):
            number = float(value[:-2].strip())
            return number * 100

        elif value.lower().endswith("l"):
            number = float(value[:-1].strip())
            return number

        else:
            return None

    except ValueError:
        return None



df["Price_Lakhs"] = df["Price"].apply(convert_price)
print("\n--- UNRECOGNIZED PRICE FORMATS ---")
print(df.loc[df["Price_Lakhs"].isna(), "Price"].unique()[:20])

print("\nUnrecognized price records:",
      df["Price_Lakhs"].isna().sum())

# Extract city from location
df["City"] = df["Location"].str.rsplit(",", n=1).str[-1].str.strip()

# Extract locality
df["Locality"] = df["Location"].str.rsplit(",", n=1).str[0].str.strip()

# Extract BHK from property title
def extract_bhk(value):
    match = re.search(r"(\d+)\s*BHK", str(value), re.IGNORECASE)
    return int(match.group(1)) if match else None


df["BHK"] = df["Property Title"].apply(extract_bhk)

# Select useful columns
clean_df = df[
    ["City", "Locality", "Total_Area", "BHK",
     "Baths", "Price_Lakhs"]
].copy()

# Convert numerical columns
numeric_columns = [
    "Total_Area", "BHK", "Baths", "Price_Lakhs"
]

for column in numeric_columns:
    clean_df[column] = pd.to_numeric(
        clean_df[column], errors="coerce"
    )

# Remove invalid and incomplete records
clean_df = clean_df.dropna()

clean_df = clean_df[
    (clean_df["Total_Area"] > 0) &
    (clean_df["BHK"] > 0) &
    (clean_df["Baths"] > 0) &
    (clean_df["Price_Lakhs"] > 0)
]

# Save cleaned dataset
output_path = "dataset/processed/cleaned_real_estate.csv"
clean_df.to_csv(output_path, index=False)

# Display results
print("\nDATA CLEANING COMPLETED!")
print("Original records:", len(df))
print("Cleaned records:", len(clean_df))

print("\nCITY DISTRIBUTION:")
print(clean_df["City"].value_counts())

print("\nCLEANED DATA PREVIEW:")
print(clean_df.head())

print("\nSaved to:", output_path)
print("\n--- FINAL DATASET SUMMARY ---")
print("Total cleaned records:", len(clean_df))

print("\nRecords per city:")
print(clean_df["City"].value_counts())

print("\nMissing values:")
print(clean_df.isnull().sum())

print("\nPrice statistics (in lakhs):")
print(clean_df["Price_Lakhs"].describe())