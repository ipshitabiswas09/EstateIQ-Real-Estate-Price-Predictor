
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(
    "dataset/processed/cleaned_real_estate.csv"
)

sns.set_theme(style="whitegrid")

# 1. Properties by city
plt.figure(figsize=(10, 6))
sns.countplot(
    data=df,
    x="City",
    order=df["City"].value_counts().index
)
plt.title("Number of Properties by City")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("dataset/processed/city_distribution.png")
plt.show()

# 2. Price distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["Price_Lakhs"], bins=50, kde=True)
plt.title("Distribution of Property Prices")
plt.xlabel("Price (Lakhs)")
plt.tight_layout()
plt.savefig("dataset/processed/price_distribution.png")
plt.show()

# 3. Average price by city
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x="City", y="Price_Lakhs")
plt.title("Average Property Price by City")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("dataset/processed/average_price_by_city.png")
plt.show()

print("All three graphs created successfully!")
