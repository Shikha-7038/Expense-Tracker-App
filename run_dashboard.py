# run_dashboard.py - Place in project root (Expense-Tracker-App/)
import os
import sys
import subprocess

print("=" * 50)
print("Expense Tracker Dashboard Launcher")
print("=" * 50)

# Check if data exists
if not os.path.exists('data/cleaned_expenses.csv') and not os.path.exists('data/expenses.csv'):
    print("\nData files not found! Generating sample data first...")
    
    # Create data directory
    os.makedirs('data', exist_ok=True)
    
    # Generate sample data
    import pandas as pd
    import numpy as np
    from datetime import datetime
    
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    np.random.seed(42)
    
    sample_data = []
    categories = ['Food', 'Transport', 'Rent', 'Entertainment', 'Shopping', 'Bills', 'Healthcare']
    
    for date in dates:
        num_transactions = np.random.randint(0, 4)
        for _ in range(num_transactions):
            category = np.random.choice(categories)
            if category == 'Rent':
                amount = np.random.randint(8000, 12000)
            elif category == 'Bills':
                amount = np.random.randint(500, 3000)
            elif category == 'Food':
                amount = np.random.randint(50, 1500)
            elif category == 'Shopping':
                amount = np.random.randint(200, 5000)
            else:
                amount = np.random.randint(50, 2000)
            
            sample_data.append({
                'Date': date,
                'Category': category,
                'Description': f'Sample {category} expense',
                'Amount': amount,
                'Type': 'Expense'
            })
    
    income_dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='MS')
    for date in income_dates:
        sample_data.append({
            'Date': date,
            'Category': 'Salary',
            'Description': 'Monthly salary',
            'Amount': np.random.randint(35000, 45000),
            'Type': 'Income'
        })
    
    df = pd.DataFrame(sample_data)
    df.to_csv('data/expenses.csv', index=False)
    
    # Create cleaned version
    df['Date'] = pd.to_datetime(df['Date'])
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day
    df['Weekday'] = df['Date'].dt.day_name()
    df['Week_Number'] = df['Date'].dt.isocalendar().week
    df['Quarter'] = df['Date'].dt.quarter
    df['Is_High_Value'] = df['Amount'] > df['Amount'].quantile(0.90)
    
    df.to_csv('data/cleaned_expenses.csv', index=False)
    print("Sample data created successfully!\n")

# Change to src directory
os.chdir('src')

# Run the dashboard
print("Starting Streamlit dashboard...")
print("Open your browser to http://localhost:8501")
print("Press Ctrl+C to stop\n")

subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'app.py'])