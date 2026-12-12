
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# Load dataset
df = pd.read_csv("dataset/processed/model_dataset.csv")

# Exclude Thane because it has only 6 records
df = df[df["City"] != "Thane"].copy()

# Select input features and target
X = df[["City", "Locality", "Total_Area", "BHK", "Baths"]]
y = df["Price_Lakhs"]

# Preprocessing
categorical_features = ["City", "Locality"]
numerical_features = ["Total_Area", "BHK", "Baths"]

preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ("num", SimpleImputer(strategy="median"), numerical_features)
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Models
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )
}

best_score = float("-inf")
best_model = None

for name, algorithm in models.items():
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", algorithm)
    ])

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    r2 = r2_score(y_test, predictions)
    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(y_test, predictions) ** 0.5

    print("\n", name)
    print("R2 Score:", round(r2, 4))
    print("MAE:", round(mae, 2), "lakhs")
    print("RMSE:", round(rmse, 2), "lakhs")

    if r2 > best_score:
        best_score = r2
        best_model = pipeline

# Save best model
joblib.dump(best_model, "models/best_model.pkl")

print("\nBest model saved successfully!")
