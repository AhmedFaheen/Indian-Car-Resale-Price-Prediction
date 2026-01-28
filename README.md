# Indian Car Resale Price Prediction with AI Advisor

An end-to-end machine learning application that predicts the resale price of used cars in the Indian market and explains the prediction using a local Large Language Model (LLM).

This project combines traditional machine learning with explainable AI and a modern Streamlit dashboard.

---

## 🚀 Project Overview

The application:
- Uses a real Indian used-car dataset (CarDekho-style data)
- Trains a Linear Regression model to predict resale price
- Serves predictions through an interactive Streamlit web app
- Integrates a local LLM (Ollama) to explain predictions in simple language

The LLM **does not** predict prices — it only explains the ML model output.

---

## 🧠 Architecture & Workflow

1. **Data Collection**
   - Real used-car listings from the Indian market

2. **Data Preprocessing**
   - Cleaning
   - Feature selection
   - Encoding categorical variables

3. **Model Training**
   - Linear Regression
   - Evaluation using MAE, RMSE, and R² score
   - Model saved as `.pkl`

4. **Prediction Layer**
   - Loads trained model
   - Accepts user inputs
   - Generates resale price prediction

5. **AI Advisor**
   - Uses a local LLM via Ollama
   - Explains *why* the predicted price is high or low
   - Highlights important influencing factors

6. **Frontend**
   - Built with Streamlit
   - Glassmorphism UI
   - Animated gradient background
   - Sidebar navigation
   - Clean, professional layout

---

## 📂 Project Structure

Indian-Car-Resale-Price-Prediction/
│
├── data/
│ ├── raw/
│ │ └── cardekho_dataset.csv
│ └── processed/
│ └── cleaned_car_data.csv
│
├── models/
│ ├── linear_regression_model.pkl
│ └── model_features.pkl
│
├── notebooks/
│ ├── 01_data_understanding.ipynb
│ ├── 02_data_cleaning.ipynb
│ ├── 03_model_training.ipynb
│ └── 04_model_evaluation.ipynb
│
├── src/
│ ├── init.py
│ ├── data_preprocessing.py
│ ├── model_training.py
│ ├── prediction.py
│ └── llm_advisor.py
│
├── app.py
├── requirements.txt
└── README.md

yaml
Copy code

---

## 🧪 Model Performance (Example)

- MAE: ~1.05 lakh
- RMSE: ~1.59 lakh
- R² Score: ~0.83

(Exact values may vary slightly depending on dataset version.)

---

## 🖥️ Running the Application

### 1️⃣ Start Ollama (if not already running)

ollama serve

arduino
Copy code

Make sure at least one model is available:
ollama list

yaml
Copy code

Example models:
- `llama3:8b`
- `deepseek-r1`

---

### 2️⃣ Install dependencies

pip install -r requirements.txt

yaml
Copy code

---

### 3️⃣ Run Streamlit app

streamlit run app.py

r
Copy code

Open the browser at:
http://localhost:8501

yaml
Copy code

---

## ✨ Key Features

- Real-world dataset (not synthetic)
- Interpretable ML model
- AI-generated explanations
- Fully offline capable (local LLM)
- Clean modular codebase
- Interview-ready project structure

---

## ⚠️ Notes

- The LLM is used **only for explanations**, not predictions
- Ollama must be running for AI explanations
- The app works without AI if the advisor is disabled

---

## 👤 Use Cases

- Data science portfolio project
- ML + LLM integration demo
- Interview walkthrough
- Learning end-to-end ML system design

---

## 📜 License

This project is for educational and demonstration purposes.