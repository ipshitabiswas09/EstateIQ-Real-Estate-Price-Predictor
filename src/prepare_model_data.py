
import pandas as pd

df = pd.read_csv(
    "dataset/processed/cleaned_real_estate.csv"
)

# Calculate price per square foot
df["Price_per_SQFT"] = (
    df["Price_Lakhs"] * 100000 / df["Total_Area"]
)

# Calculate IQR limits
Q1 = df["Price_per_SQFT"].quantile(0.25)
Q3 = df["Price_per_SQFT"].quantile(0.75)
IQR = Q3 - Q1

lower = max(0, Q1 - 1.5 * IQR)
upper = Q3 + 1.5 * IQR

# Filter extreme price-per-sq-ft values
model_df = df[
    (df["Price_per_SQFT"] >= lower) &
    (df["Price_per_SQFT"] <= upper)
].copy()

# Save model dataset
model_df.to_csv(
    "dataset/processed/model_dataset.csv",
    index=False
)

print("MODEL DATASET PREPARED")
print("Original records:", len(df))
print("Model records:", len(model_df))
print("Removed by IQR rule:", len(df) - len(model_df))
print("Price per SQFT limits:", lower, "to", upper)
print("\nCity distribution:")
print(model_df["City"].value_counts())
