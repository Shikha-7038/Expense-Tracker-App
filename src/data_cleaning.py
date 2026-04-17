"""
Expense Tracker App - Data Cleaning & Preprocessing
Cleans raw expense data for analysis
"""

import pandas as pd
import numpy as np

def load_data(file_path='../data/expenses.csv'):
    """
    Load the raw expense data
    """
    print("📂 Loading data...")
    df = pd.read_csv(file_path)
    print(f"✅ Loaded {len(df)} records")
    return df

def inspect_data(df):
    """
    Perform initial data inspection
    """
    print("\n" + "=" * 50)
    print("🔍 DATA INSPECTION")
    print("=" * 50)
    
    print("\n❓ Missing Values:")
    print(df.isnull().sum())
    
    print("\n📊 Data Types:")
    print(df.dtypes)
    
    print("\n📋 Unique Categories:")
    print(df['Category'].unique())
    
    print("\n🧾 Transaction Types:")
    print(df['Type'].unique())
    
    return df

def clean_data(df):
    """
    Clean and preprocess the data
    """
    print("\n" + "=" * 50)
    print("🧹 DATA CLEANING")
    print("=" * 50)
    
    original_count = len(df)
    
    # Step 1: Remove duplicates
    df = df.drop_duplicates()
    duplicates_removed = original_count - len(df)
    print(f"✅ Removed {duplicates_removed} duplicate rows")
    
    # Step 2: Handle missing values
    print("\n🔧 Handling missing values...")
    df = df.dropna(subset=['Date', 'Amount', 'Category', 'Type'])
    print(f"✅ Removed rows with missing critical data")
    
    # Step 3: Convert data types
    print("\n🔄 Converting data types...")
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    
    # Remove any rows where conversion failed
    df = df.dropna(subset=['Date', 'Amount'])
    print(f"✅ Converted Date to datetime and Amount to numeric")
    
    # Step 4: Standardize text columns
    print("\n📝 Standardizing text columns...")
    df['Category'] = df['Category'].astype(str).str.strip().str.title()
    df['Type'] = df['Type'].astype(str).str.strip().str.title()
    df['Description'] = df['Description'].astype(str).str.strip().str.title()
    print(f"✅ Standardized Category, Type, and Description")
    
    # Step 5: Validate amounts (no negative expenses)
    df.loc[(df['Type'] == 'Expense') & (df['Amount'] < 0), 'Amount'] = abs(df['Amount'])
    print(f"✅ Fixed negative expense amounts")
    
    # Step 6: Create new features
    print("\n✨ Creating new features...")
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day
    df['Weekday'] = df['Date'].dt.day_name()
    df['Week_Number'] = df['Date'].dt.isocalendar().week
    df['Quarter'] = df['Date'].dt.quarter
    print(f"✅ Added: Year, Month, Month_Name, Day, Weekday, Week_Number, Quarter")
    
    # Step 7: Flag high-value transactions
    expense_threshold = df[df['Type'] == 'Expense']['Amount'].quantile(0.90)
    df['Is_High_Value'] = (df['Amount'] > expense_threshold) & (df['Type'] == 'Expense')
    print(f"✅ Added High-Value flag (threshold: ₹{expense_threshold:,.2f})")
    
    return df

def validate_cleaned_data(df):
    """
    Validate the cleaned dataset
    """
    print("\n" + "=" * 50)
    print("✅ VALIDATION REPORT")
    print("=" * 50)
    
    print(f"\n📊 Final dataset shape: {df.shape}")
    print(f"💰 Total Expenses: ₹{df[df['Type']=='Expense']['Amount'].sum():,.2f}")
    print(f"💵 Total Income: ₹{df[df['Type']=='Income']['Amount'].sum():,.2f}")
    print(f"💹 Net Savings: ₹{(df[df['Type']=='Income']['Amount'].sum() - df[df['Type']=='Expense']['Amount'].sum()):,.2f}")
    
    print(f"\n📅 Date Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"🏷️ Categories: {df['Category'].nunique()}")
    print(f"💰 Average Transaction: ₹{df['Amount'].mean():,.2f}")
    
    # Check for any remaining issues
    print("\n🔍 Final checks:")
    print(f"  - Missing dates: {df['Date'].isnull().sum()}")
    print(f"  - Missing amounts: {df['Amount'].isnull().sum()}")
    print(f"  - Invalid categories: {df['Category'].isnull().sum()}")
    
    return df

def save_cleaned_data(df, file_path='../data/cleaned_expenses.csv'):
    """
    Save the cleaned dataset
    """
    df.to_csv(file_path, index=False)
    print(f"\n💾 Cleaned data saved to: {file_path}")
    return file_path

def main():
    """
    Main execution function
    """
    print("\n" + "=" * 60)
    print("💰 EXPENSE TRACKER - DATA CLEANING PIPELINE")
    print("=" * 60)
    
    # Load data
    df = load_data()
    
    # Inspect
    df = inspect_data(df)
    
    # Clean
    df = clean_data(df)
    
    # Validate
    df = validate_cleaned_data(df)
    
    # Save
    save_cleaned_data(df)
    
    print("\n" + "=" * 60)
    print("🎉 DATA CLEANING COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    return df

if __name__ == "__main__":
    df = main()