# 🏠 House Price Prediction System

An end-to-end Machine Learning web application designed to predict real estate market prices based on block demographics and property characteristics. This project covers the complete lifecycle from data extraction and exploratory data analysis to model training and interactive web deployment.

---

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Project Phases & Workflow](#project-phases--workflow)
3. [Tech Stack](#tech-stack)
4. [Directory Structure](#directory-structure)
5. [Installation & Setup Guide](#installation--setup-guide)
6. [How to Run the Application](#how-to-run-the-application)
7. [Model Evaluation Metrics](#model-evaluation-metrics)

---

## 🔍 1. Project Overview
Real estate valuation is complex, relying heavily on variables like location income, house age, and room counts. This system uses a **Random Forest Regressor** model trained on housing dataset samples to provide fast, data-driven house price evaluations through an interactive user interface[cite: 3, 5, 6].

---

## ⚙️ 2. Project Phases & Workflow
* **Phase 1 & 2 (Problem Statement & Dataset):** Formulated property valuation objectives and sourced structural housing data from Kaggle / open-source repositories[cite: 3].
* **Phase 3 (Preprocessing):** Handled missing values, filtered datasets, and split data into training and testing subsets ($80/20$ split)[cite: 3].
* **Phase 4 (EDA):** Performed Exploratory Data Analysis using correlation heatmaps, distribution plots, and box plots to inspect data distribution and outliers[cite: 3, 4].
* **Phase 5 & 6 (Model Training & Evaluation):** Trained a machine learning regression model and evaluated its performance using metrics like $R^2$ Score and RMSE[cite: 4, 5].
* **Phase 7 (Application Development):** Integrated the trained model into a user-friendly **Streamlit** web application[cite: 5, 6].

---

## 🛠️ 3. Tech Stack
* **Programming Language:** Python
* **Data Manipulation & Analysis:** Pandas, NumPy[cite: 5]
* **Visualization:** Matplotlib, Seaborn[cite: 5]
* **Machine Learning:** Scikit-learn (Random Forest Regressor)[cite: 5]
* **Model Experimentation:** Google Colab[cite: 5]
* **Application Framework:** Streamlit (Hosted locally via VS Code)[cite: 5, 6]

---

## 📂 4. Directory Structure
```text
house-price-prediction/
│
├── app.py             # Main Streamlit web application script
├── model.pkl          # Trained Machine Learning model file (exported from Colab)
├── .venv              # Virtual environment for project dependencies
└── README.md          # Project documentation