
import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "dataset/processed/cleaned_real_estate.csv"
)

# Price column
price = df["Price_Lakhs"]

# Calculate quartiles and IQR
Q1 = price.quantile(0.25)
Q3 = price.quantile(0.75)
IQR = Q3 - Q1

# Calculate outlier limits
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

# Identify possible outliers
outliers = df[
    (price < lower_limit) |
    (price > upper_limit)
]

print("--- OUTLIER ANALYSIS ---")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)

print("\nTotal records:", len(df))
print("Potential outliers:", len(outliers))

print("\n--- TOP 15 MOST EXPENSIVE PROPERTIES ---")
print(
    df.nlargest(15, "Price_Lakhs")[
        ["City", "Locality", "BHK", "Total_Area", "Price_Lakhs"]
    ].to_string(index=False)
)

# Calculate implied price per square foot
df["Calculated_Price_per_SQFT"] = (
    df["Price_Lakhs"] * 100000 / df["Total_Area"]
)

print("\n--- HIGHEST PRICE PER SQFT ---")

print(
    df.nlargest(15, "Calculated_Price_per_SQFT")[
        ["City", "Locality", "BHK",
         "Total_Area", "Price_Lakhs",
         "Calculated_Price_per_SQFT"]
    ].to_string(index=False)
)

print("\n--- PRICE PER SQFT STATISTICS ---")
print(df["Calculated_Price_per_SQFT"].describe())
