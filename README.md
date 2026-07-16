# ⚡ Energy Consumption Prediction System using PCA & FastAPI

## 📌 Project Overview

This project is a Machine Learning web application developed as **Week 3** of the AI/ML Internship program.

The objective of this project is to predict industrial energy consumption using historical electrical measurements. The project demonstrates the complete Machine Learning workflow, including data preprocessing, dimensionality reduction using Principal Component Analysis (PCA), model training, model evaluation, and deployment through FastAPI.

The application also provides an interactive web interface where users can enter electrical parameters and receive predicted energy consumption values in real time.

---

# 🎯 Objectives

- Understand the importance of dimensionality reduction.
- Apply Principal Component Analysis (PCA).
- Reduce feature dimensionality while preserving maximum information.
- Train a Machine Learning regression model.
- Evaluate model performance.
- Deploy the trained model using FastAPI.
- Create an interactive prediction interface.

---

# 📂 Dataset

The project uses the **Industrial Energy Consumption Dataset**.

The dataset contains various electrical measurements collected from an industrial facility.

### Features

- Date
- Lagging Current Reactive Power (kVarh)
- Leading Current Reactive Power (kVarh)
- CO₂ Emission
- Lagging Current Power Factor
- Leading Current Power Factor
- NSM (Number of Seconds from Midnight)
- Week Status
- Day of Week
- Load Type
- Hour
- Month
- Weekend Indicator
- Power Factor Ratio
- High Load Indicator

### Target Variable

Energy Consumption

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- PCA
- Random Forest Regressor
- Joblib
- FastAPI
- Jinja2
- HTML
- CSS
- Uvicorn

---

# 📊 Exploratory Data Analysis (EDA)

The following analyses were performed:

- Dataset overview
- Missing value analysis
- Feature distribution
- Correlation Heatmap
- Energy Consumption by Hour
- Energy Consumption by Load Type

Visualizations generated:

- Correlation Heatmap
- Hourly Energy Consumption
- Load Type Distribution

---

# ⚙ Data Preprocessing

The following preprocessing steps were performed:

- Removed unnecessary columns
- Handled categorical variables
- Feature Engineering
- Feature Scaling using StandardScaler
- Data Normalization

---

# 📉 Principal Component Analysis (PCA)

Principal Component Analysis (PCA) was applied to reduce the dimensionality of the dataset while retaining most of the important information.

The following analyses were performed:

- Standardization
- PCA Transformation
- Explained Variance Ratio
- Scree Plot
- Cumulative Explained Variance Plot

Benefits of PCA:

- Reduces dimensionality
- Removes redundant information
- Improves model efficiency
- Reduces overfitting
- Faster prediction

---

# 🤖 Machine Learning Model

The processed dataset was used to train a Random Forest Regression model.

### Model Pipeline

Dataset

↓

Data Cleaning

↓

Feature Engineering

↓

StandardScaler

↓

Principal Component Analysis

↓

Random Forest Regressor

↓

Prediction

---

# 🌐 FastAPI Web Application

The trained model was deployed using FastAPI.

The web application consists of:

## 🏠 Home Page

- Introduction
- Navigation buttons

---

## 📊 Dashboard

Displays visualizations including:

- Energy Consumption by Hour
- Load Type Analysis
- Correlation Heatmap

---

## 🔮 Prediction Page

Users can enter electrical parameters such as:

- Date
- Reactive Power
- Power Factors
- Week Status
- Load Type
- Hour
- Month
- Weekend
- High Load

The application predicts the expected energy consumption.

---

# 📁 Project Structure

```
Week3_FastAPI/
│
├── main.py
├── model.joblib
├── requirements.txt
├── README.md
│
├── templates/
│   ├── home.html
│   ├── dashboard.html
│   └── predict.html
│
├── static/
│   ├── style.css
│   ├── energy_hour.png
│   ├── load_type.png
│   └── correlation_heatmap.png
│
└── notebooks/
    └── week3IT.ipynb
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Energy-Consumption-Prediction.git
```

Move into the project directory

```bash
cd Energy-Consumption-Prediction
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
uvicorn main:app --reload
```

Open

```
http://127.0.0.1:8000
```

---

# 📈 Model Workflow

```
Industrial Dataset

↓

Data Cleaning

↓

Feature Engineering

↓

Feature Scaling

↓

Principal Component Analysis

↓

Random Forest Regressor

↓

Model Evaluation

↓

Model Deployment

↓

FastAPI Web Application
```

---

# 📷 Application Screenshots

Include screenshots of:

- Home Page
- Dashboard
- Prediction Page
- Prediction Result

---

# 📌 Future Improvements

- Deep Learning implementation
- Hyperparameter Optimization
- Cloud Deployment
- Real-time Data Prediction
- Interactive Dashboard
- API Authentication
- Model Monitoring

---

# 📚 Learning Outcomes

Through this project, the following concepts were learned:

- Data Preprocessing
- Feature Engineering
- StandardScaler
- Principal Component Analysis (PCA)
- Random Forest Regression
- Model Evaluation
- Model Deployment
- FastAPI
- HTML Templates
- CSS Styling
- Joblib Model Serialization

---

# 📦 Requirements

```
fastapi
uvicorn
jinja2
python-multipart
pandas
numpy
matplotlib
seaborn
scikit-learn
joblib
```

Install using

```bash
pip install -r requirements.txt
```

---

# ⚠ Note

The trained model (`model.joblib`) is **not included in this repository** because its size exceeds GitHub's 100 MB file size limit.

You can regenerate the model by running the provided notebook (`week3IT.ipynb`), which performs data preprocessing, PCA, model training, evaluation, and saves the trained model.

---
