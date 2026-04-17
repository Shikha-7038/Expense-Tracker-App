# 💰 Expense Tracker App - Data Science Project

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0.3-green.svg)](https://pandas.pydata.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25.0-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📌 Project Overview

A comprehensive **data-driven expense tracking application** that helps users analyze their spending patterns, track income vs expenses, and gain actionable financial insights. Built with Python, this project demonstrates end-to-end data science workflow from data generation to interactive dashboard deployment.

### 🎯 Objective

To build a system that:
- Tracks and categorizes expenses automatically
- Visualizes spending patterns through interactive charts
- Generates actionable insights for better financial decisions
- Demonstrates industry-ready data analysis skills

### 🏢 Industry Relevance

Expense tracking is a critical feature in FinTech applications. Companies like **Google Pay**, **CRED**, **Mint**, **Razorpay**, **PhonePe**, and **Splitwise** use similar data-driven systems to help users manage finances.

---

## 📊 Key Features

- ✅ **Synthetic Data Generation** - Creates realistic expense data for analysis
- 🔄 **Automated Data Cleaning** - Handles missing values, standardizes categories
- 📈 **Exploratory Data Analysis** - Category analysis, monthly trends, patterns
- 📊 **Interactive Dashboard** - Built with Streamlit for real-time exploration
- 💡 **Actionable Insights** - Generates personalized spending recommendations
- 📁 **Professional Visualizations** - Bar charts, pie charts, trend lines

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.8+ |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Dashboard | Streamlit |
| Data Storage | CSV files |

---

## 📁 Project Structure

```
Expense-Tracker-App/
│
├── data/
│ ├── expenses.csv # Raw generated data
│ └── cleaned_expenses.csv # Cleaned & processed data
│
├── src/
│ ├── create_dataset.py # Synthetic data generator
│ ├── data_cleaning.py # Data preprocessing
│ ├── eda_analysis.py # EDA & visualizations
│ └── app.py # Streamlit dashboard
│
├── outputs/
│ └── insights.txt # Generated insights
│
├── images/
│ └── *.png # All chart outputs
│
├── README.md # Project documentation
└── requirements.txt # Dependencies
```