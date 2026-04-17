"""
Expense Tracker App - Synthetic Dataset Generator
Creates realistic expense data for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# ============================================
# CONFIGURATION
# ============================================

START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2024, 12, 31)
NUM_TRANSACTIONS = 500

# Categories and their typical amounts
CATEGORIES = {
    'Food': {'min': 50, 'max': 1500, 'type': 'Expense', 'probability': 0.30},
    'Transport': {'min': 20, 'max': 500, 'type': 'Expense', 'probability': 0.15},
    'Rent': {'min': 8000, 'max': 12000, 'type': 'Expense', 'probability': 0.05},
    'Entertainment': {'min': 100, 'max': 2000, 'type': 'Expense', 'probability': 0.10},
    'Shopping': {'min': 200, 'max': 5000, 'type': 'Expense', 'probability': 0.12},
    'Bills': {'min': 500, 'max': 3000, 'type': 'Expense', 'probability': 0.10},
    'Healthcare': {'min': 200, 'max': 2000, 'type': 'Expense', 'probability': 0.06},
    'Education': {'min': 300, 'max': 1500, 'type': 'Expense', 'probability': 0.04},
    'Salary': {'min': 35000, 'max': 45000, 'type': 'Income', 'probability': 0.03},
    'Freelance': {'min': 2000, 'max': 10000, 'type': 'Income', 'probability': 0.03},
    'Gifts': {'min': 500, 'max': 3000, 'type': 'Income', 'probability': 0.02},
}

# Descriptions for each category
DESCRIPTIONS = {
    'Food': ['Pizza order', 'Grocery shopping', 'Restaurant dinner', 'Coffee shop', 'Lunch break'],
    'Transport': ['Uber ride', 'Metro card', 'Fuel', 'Bus ticket', 'Taxi'],
    'Rent': ['Monthly rent payment', 'Room rent', 'Apartment rent'],
    'Entertainment': ['Movie ticket', 'Concert ticket', 'Netflix subscription', 'Gaming'],
    'Shopping': ['Clothes', 'Electronics', 'Home decor', 'Shoes'],
    'Bills': ['Electricity bill', 'Internet bill', 'Mobile recharge', 'Water bill'],
    'Healthcare': ['Doctor visit', 'Medicine', 'Gym membership'],
    'Education': ['Course fee', 'Books', 'Online class'],
    'Salary': ['Monthly salary', 'Bonus payment'],
    'Freelance': ['Project payment', 'Consulting fee'],
    'Gifts': ['Birthday gift', 'Festival bonus', 'Cash gift'],
}

def generate_expense_data():
    """
    Generate synthetic expense/income data
    """
    dates = []
    categories = []
    amounts = []
    descriptions = []
    types = []
    
    current_date = START_DATE
    date_range = (END_DATE - START_DATE).days
    
    for _ in range(NUM_TRANSACTIONS):
        # Random date within range
        random_days = random.randint(0, date_range)
        transaction_date = START_DATE + timedelta(days=random_days)
        dates.append(transaction_date)
        
        # Select category based on probability
        category = random.choices(
            list(CATEGORIES.keys()),
            weights=[CATEGORIES[c]['probability'] for c in CATEGORIES.keys()]
        )[0]
        categories.append(category)
        
        # Generate amount based on category
        cat_info = CATEGORIES[category]
        amount = random.randint(cat_info['min'], cat_info['max'])
        
        # Add some randomness - occasional big expenses
        if random.random() < 0.05:  # 5% chance of unusual expense
            amount = amount * random.uniform(1.5, 3)
            amount = int(amount)
        
        amounts.append(amount)
        types.append(cat_info['type'])
        
        # Select random description for category
        desc_list = DESCRIPTIONS.get(category, ['General expense'])
        descriptions.append(random.choice(desc_list))
    
    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Category': categories,
        'Description': descriptions,
        'Amount': amounts,
        'Type': types
    })
    
    # Sort by date
    df = df.sort_values('Date').reset_index(drop=True)
    
    # Add some seasonal patterns (higher expenses in December)
    df['Month'] = pd.to_datetime(df['Date']).dt.month
    df.loc[df['Month'] == 12, 'Amount'] = df.loc[df['Month'] == 12, 'Amount'] * 1.3
    df['Amount'] = df['Amount'].astype(int)
    
    # Drop temporary Month column
    df = df.drop('Month', axis=1)
    
    return df

def save_dataset():
    """
    Generate and save the dataset
    """
    print("=" * 50)
    print("💰 EXPENSE TRACKER - DATASET GENERATION")
    print("=" * 50)
    
    # Generate data
    df = generate_expense_data()
    
    # Save to CSV
    file_path = '../data/expenses.csv'
    df.to_csv(file_path, index=False)
    
    print(f"\n✅ Dataset created successfully!")
    print(f"📁 Saved to: {file_path}")
    print(f"📊 Total transactions: {len(df)}")
    print(f"💰 Total expenses: ₹{df[df['Type']=='Expense']['Amount'].sum():,.2f}")
    print(f"💵 Total income: ₹{df[df['Type']=='Income']['Amount'].sum():,.2f}")
    
    # Preview
    print("\n📋 Data Preview (first 5 rows):")
    print(df.head())
    
    print("\n📊 Dataset Info:")
    print(df.info())
    
    print("\n📈 Category Summary:")
    category_summary = df.groupby('Category').agg({
        'Amount': ['sum', 'count', 'mean']
    }).round(2)
    print(category_summary)
    
    return df

if __name__ == "__main__":
    df = save_dataset()