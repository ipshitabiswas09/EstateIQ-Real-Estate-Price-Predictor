# 🏡 EstateIQ – Real Estate Price Predictor

## 📌 About the Project

EstateIQ is a real estate price prediction project developed using Python and Machine Learning. The main aim of this project is to estimate residential property prices in different Indian cities based on details like location, area, number of bedrooms (BHK), and bathrooms.

I developed this project to understand how Machine Learning can be used to analyse real estate data and predict property prices through a simple web application.

## ✨ Features

- 🏙️ Predicts property prices across multiple Indian cities.
- 📍 Takes locality and property details as input.
- 🤖 Uses Machine Learning models for price prediction.
- 📊 Compares Linear Regression and Random Forest.
- 🗂️ Saves previous predictions using SQLite.
- 📈 Displays prediction statistics through a dashboard.
- 📉 Includes charts to understand the dataset.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Main programming language |
| 🌐 Flask | Web application development |
| 🐼 Pandas | Data handling and cleaning |
| 🔢 NumPy | Numerical calculations |
| 🤖 Scikit-learn | Machine Learning |
| 📊 Matplotlib | Creating graphs |
| 🎨 Seaborn | Data visualization |
| 🧱 HTML | Web page structure |
| 🎨 CSS | Interface design |
| ⚡ JavaScript | Interactive dashboard charts |
| 🗄️ SQLite | Storing prediction history |
| 📦 Joblib | Saving the trained model |

## 🤖 Machine Learning Models

For this project, I trained and compared two regression algorithms:

1. Linear Regression
2. Random Forest Regression

The models were evaluated using R² Score, Mean Absolute Error (MAE), and Root Mean Squared Error (RMSE).

### 📊 Model Results

| Metric | Linear Regression | Random Forest |
|---|---:|---:|
| R² Score | 0.4609 | 0.5663 |
| MAE | ₹33.14 Lakhs | ₹27.27 Lakhs |
| RMSE | ₹67.30 Lakhs | ₹60.37 Lakhs |

Based on these results, Random Forest performed better than Linear Regression, so I selected it for the prediction application.

## 📁 Project Structure

```text
EstateIQ/
│
├── app.py
├── README.md
├── .gitignore
├── dataset/
│   ├── raw/
│   └── processed/
├── models/
├── src/
├── templates/
├── static/
└── database/
```

## ⚙️ How to Run the Project

### 1️⃣ Clone the repository

```bash
git clone https://github.com/ipshitabiswas09/EstateIQ-Real-Estate-Price-Predictor.git
```

### 2️⃣ Open the project folder

```bash
cd EstateIQ-Real-Estate-Price-Predictor
```

### 3️⃣ Create a virtual environment

```bash
python3 -m venv venv
```

### 4️⃣ Activate the environment

```bash
source venv/bin/activate
```

### 5️⃣ Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn flask joblib
```

### 6️⃣ Train the model

The trained model file is not included in this repository because it exceeds GitHub's individual file size limit.

Generate it by running:

```bash
python src/train_model.py
```

This will create the model file inside the `models` folder.

### 7️⃣ Start the application

```bash
mkdir -p database
python app.py
```

Open your browser and visit:

`http://127.0.0.1:5000`

## 🧩 Main Parts of the Project

- 🧹 **Data Cleaning:** Preparing the dataset and removing unsuitable records.
- 📊 **Data Visualization:** Understanding property prices and their distribution across cities.
- 🧠 **Model Training:** Training and comparing regression algorithms.
- 🏠 **Price Prediction:** Generating estimated property prices from user inputs.
- 🗂️ **Prediction History:** Keeping records of previous predictions.
- 📈 **Dashboard:** Displaying statistics and charts based on saved predictions.

## ⚠️ Limitations

The predictions depend on the dataset used for training. The dataset may not represent current property market conditions, so predicted prices should be treated as estimates and not actual market valuations.

## 🎓 Project Details

- **Project Name:** EstateIQ – Real Estate Price Predictor
- **Domain:** Artificial Intelligence and Machine Learning
- **Main Language:** Python
- **Application Type:** Web-based Machine Learning Project

---


## 📸 Application Screenshots

Here are some screenshots of my EstateIQ project.

### 🏠 Property Price Prediction
![Prediction Page](screenshots/prediction_page.png)

### 📊 Analytics Dashboard
![Analytics Dashboard](screenshots/analytics_dashboard.png)

### 🗂️ Prediction History
![Prediction History](screenshots/prediction_history.png)

💻 *Developed as part of my academic project to explore the practical use of Python and Machine Learning in real estate price prediction.*