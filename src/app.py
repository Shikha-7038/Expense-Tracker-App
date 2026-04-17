"""
Expense Tracker App - Streamlit Dashboard
Interactive web application for expense analysis
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os

# REMOVED the sys.stdout redirection - this was causing the error
# DO NOT modify sys.stdout when using Streamlit!

# Page configuration
st.set_page_config(
    page_title="Expense Tracker Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2ecc71;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
    }
    .insight-text {
        background-color: #e8f4fd;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #3498db;
    }
    </style>
""", unsafe_allow_html=True)

# Get the correct file paths
def get_data_path(filename):
    """
    Get the correct path to data files
    Works whether running from src/ directory or project root
    """
    # Possible paths to check
    possible_paths = [
        os.path.join('data', filename),           # From project root
        os.path.join('..', 'data', filename),     # From src directory
        os.path.join(os.path.dirname(__file__), '..', 'data', filename),  # Absolute from script
        os.path.join(os.getcwd(), 'data', filename),  # From current working directory
        os.path.join(os.getcwd(), '..', 'data', filename),  # One level up
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    return None

# Load data with caching
@st.cache_data
def load_data():
    """Load the cleaned expense data"""
    
    # Try to find the cleaned data file
    data_path = get_data_path('cleaned_expenses.csv')
    
    if data_path is None:
        # Try to find raw data if cleaned doesn't exist
        data_path = get_data_path('expenses.csv')
        
        if data_path is None:
            return None
    
    try:
        df = pd.read_csv(data_path)
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None

def check_and_create_sample_data():
    """
    Create sample data if no data exists
    """
    with st.spinner("Creating sample data..."):
        # Create sample data
        dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
        np.random.seed(42)
        
        sample_data = []
        categories = ['Food', 'Transport', 'Rent', 'Entertainment', 'Shopping', 'Bills', 'Healthcare']
        
        for date in dates:
            # Random number of transactions per day (0-3)
            num_transactions = np.random.randint(0, 4)
            for _ in range(num_transactions):
                category = np.random.choice(categories)
                # Random amount based on category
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
        
        # Add some income entries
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
        
        # Save the sample data
        os.makedirs('data', exist_ok=True)
        df.to_csv('data/expenses.csv', index=False)
        
        # Also create a cleaned version
        df_cleaned = df.copy()
        df_cleaned['Year'] = df_cleaned['Date'].dt.year
        df_cleaned['Month'] = df_cleaned['Date'].dt.month
        df_cleaned['Month_Name'] = df_cleaned['Date'].dt.month_name()
        df_cleaned['Day'] = df_cleaned['Date'].dt.day
        df_cleaned['Weekday'] = df_cleaned['Date'].dt.day_name()
        df_cleaned['Week_Number'] = df_cleaned['Date'].dt.isocalendar().week
        df_cleaned['Quarter'] = df_cleaned['Date'].dt.quarter
        df_cleaned['Is_High_Value'] = df_cleaned['Amount'] > df_cleaned['Amount'].quantile(0.90)
        
        df_cleaned.to_csv('data/cleaned_expenses.csv', index=False)
        
        st.success("Sample data created successfully!")
        return df_cleaned

def main():
    """Main dashboard function"""
    
    # Header
    st.markdown('<div class="main-header">💰 Expense Tracker Dashboard</div>', unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    # If no data found, create sample data
    if df is None:
        st.warning("No data file found. Please generate data first.")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Create Sample Data"):
                df = check_and_create_sample_data()
                st.rerun()
        with col2:
            st.info("Or run: python create_dataset.py && python data_cleaning.py")
        return
    
    # Sidebar filters
    st.sidebar.header("🔍 Filter Data")
    
    # Date range filter
    min_date = df['Date'].min().date()
    max_date = df['Date'].max().date()
    
    # Handle date range selection
    try:
        date_range = st.sidebar.date_input(
            "Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )
        
        if len(date_range) == 2:
            start_date, end_date = date_range
            filtered_df = df[(df['Date'].dt.date >= start_date) & 
                           (df['Date'].dt.date <= end_date)].copy()
        else:
            filtered_df = df.copy()
    except Exception:
        filtered_df = df.copy()
    
    # Category filter
    expense_categories = filtered_df[filtered_df['Type'] == 'Expense']['Category'].unique().tolist()
    income_categories = filtered_df[filtered_df['Type'] == 'Income']['Category'].unique().tolist()
    
    # Create filter options
    filter_options = ['All Transactions']
    if expense_categories:
        filter_options.append('All Expenses')
    if income_categories:
        filter_options.append('All Income')
    filter_options.extend(sorted(expense_categories))
    filter_options.extend(sorted(income_categories))
    
    selected_category = st.sidebar.selectbox("Category Filter", filter_options)
    
    # Transaction type filter
    transaction_type = st.sidebar.selectbox("Transaction Type", ['All', 'Expense', 'Income'])
    
    # Apply filters
    if selected_category == 'All Expenses':
        filtered_df = filtered_df[filtered_df['Type'] == 'Expense']
    elif selected_category == 'All Income':
        filtered_df = filtered_df[filtered_df['Type'] == 'Income']
    elif selected_category not in ['All Transactions', 'All Expenses', 'All Income']:
        filtered_df = filtered_df[filtered_df['Category'] == selected_category]
    
    if transaction_type != 'All':
        filtered_df = filtered_df[filtered_df['Type'] == transaction_type]
    
    # Check if filtered data is empty
    if filtered_df.empty:
        st.warning("⚠️ No data available for the selected filters. Please adjust your filters.")
        return
    
    # Display metrics in rows
    st.subheader("📊 Key Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_income = filtered_df[filtered_df['Type'] == 'Income']['Amount'].sum()
    total_expense = filtered_df[filtered_df['Type'] == 'Expense']['Amount'].sum()
    net_savings = total_income - total_expense
    savings_rate = (net_savings / total_income * 100) if total_income > 0 else 0
    
    with col1:
        st.metric("💰 Total Income", f"₹{total_income:,.2f}")
    with col2:
        st.metric("💸 Total Expenses", f"₹{total_expense:,.2f}")
    with col3:
        st.metric("💹 Net Savings", f"₹{net_savings:,.2f}", 
                  delta="Positive" if net_savings > 0 else "Negative")
    with col4:
        st.metric("📊 Savings Rate", f"{savings_rate:.1f}%")
    
    # Two columns for charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Spending by Category")
        expense_data = filtered_df[filtered_df['Type'] == 'Expense']
        if not expense_data.empty:
            category_totals = expense_data.groupby('Category')['Amount'].sum().sort_values(ascending=True)
            
            # Adjust figure size based on number of categories
            fig_height = max(6, len(category_totals) * 0.4)
            fig, ax = plt.subplots(figsize=(8, fig_height))
            
            colors = plt.cm.RdYlGn_r(np.linspace(0, 1, len(category_totals)))
            category_totals.plot(kind='barh', ax=ax, color=colors)
            ax.set_xlabel('Amount (₹)', fontsize=10)
            ax.set_title('Total Spending by Category', fontsize=12)
            ax.tick_params(axis='y', labelsize=9)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("No expense data for selected filters")
    
    with col2:
        st.subheader("📈 Monthly Trend")
        monthly_data = filtered_df.groupby(filtered_df['Date'].dt.month)['Amount'].sum()
        if not monthly_data.empty:
            fig, ax = plt.subplots(figsize=(8, 6))
            monthly_data.plot(kind='line', marker='o', ax=ax, color='#3498db', linewidth=2, markersize=8)
            ax.set_xlabel('Month', fontsize=10)
            ax.set_ylabel('Amount (₹)', fontsize=10)
            ax.set_title('Monthly Spending Trend', fontsize=12)
            ax.set_xticks(range(1, 13))
            ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
            ax.grid(True, alpha=0.3)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)
        else:
            st.info("No data for selected filters")
    
    # Income vs Expense Pie Charts
    st.subheader("📊 Income vs Expense Distribution")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Expense Breakdown**")
        expense_data = filtered_df[filtered_df['Type'] == 'Expense']
        if not expense_data.empty and len(expense_data) > 0:
            expense_by_cat = expense_data.groupby('Category')['Amount'].sum()
            if len(expense_by_cat) > 0:
                fig, ax = plt.subplots(figsize=(6, 6))
                # Limit to top 6 categories for readability
                if len(expense_by_cat) > 6:
                    top_cats = expense_by_cat.nlargest(6)
                    other_sum = expense_by_cat.iloc[6:].sum()
                    if other_sum > 0:
                        top_cats['Others'] = other_sum
                    expense_by_cat = top_cats
                ax.pie(expense_by_cat.values, labels=expense_by_cat.index, autopct='%1.1f%%', startangle=90)
                ax.set_title('Expense Breakdown', fontsize=12)
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info("No expense data")
        else:
            st.info("No expense data for selected filters")
    
    with col2:
        st.markdown("**Income Breakdown**")
        income_data = filtered_df[filtered_df['Type'] == 'Income']
        if not income_data.empty and len(income_data) > 0:
            income_by_cat = income_data.groupby('Category')['Amount'].sum()
            if len(income_by_cat) > 0:
                fig, ax = plt.subplots(figsize=(6, 6))
                ax.pie(income_by_cat.values, labels=income_by_cat.index, autopct='%1.1f%%', startangle=90)
                ax.set_title('Income Breakdown', fontsize=12)
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info("No income data")
        else:
            st.info("No income data for selected filters")
    
    # Transaction table
    st.subheader("📋 Recent Transactions")
    
    # Show top 20 recent transactions
    display_df = filtered_df.sort_values('Date', ascending=False).head(20)[['Date', 'Category', 'Description', 'Amount', 'Type']].copy()
    display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
    display_df['Amount'] = display_df['Amount'].apply(lambda x: f"₹{x:,.2f}")
    
    st.dataframe(display_df, use_container_width=True)
    
    # Insights section
    st.subheader("💡 Key Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Top spending category
        expense_categories_data = filtered_df[filtered_df['Type'] == 'Expense']
        if not expense_categories_data.empty:
            cat_spending = expense_categories_data.groupby('Category')['Amount'].sum()
            if not cat_spending.empty:
                top_category = cat_spending.idxmax()
                top_amount = cat_spending.max()
                top_percentage = (top_amount / cat_spending.sum()) * 100 if cat_spending.sum() > 0 else 0
                
                st.markdown(f"""
                <div class="insight-text">
                    <strong>🎯 Highest Spending Category:</strong><br>
                    {top_category}<br>
                    ₹{top_amount:,.2f} ({top_percentage:.1f}% of total expenses)
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        # Average daily spend
        expense_only = filtered_df[filtered_df['Type'] == 'Expense']
        if not expense_only.empty:
            days_span = (filtered_df['Date'].max() - filtered_df['Date'].min()).days
            if days_span > 0:
                avg_daily = total_expense / days_span
                st.markdown(f"""
                <div class="insight-text">
                    <strong>📅 Average Daily Spend:</strong><br>
                    ₹{avg_daily:,.2f} per day<br>
                    ₹{avg_daily * 30:,.2f} per month (estimated)
                </div>
                """, unsafe_allow_html=True)
    
    # Additional insights in expander
    with st.expander("📊 More Insights"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Most common category
            if not expense_only.empty:
                most_frequent = expense_only['Category'].mode()
                if len(most_frequent) > 0:
                    st.metric("Most Frequent Category", most_frequent[0])
        
        with col2:
            # Average transaction value
            if not filtered_df.empty:
                avg_transaction = filtered_df['Amount'].mean()
                st.metric("Average Transaction", f"₹{avg_transaction:,.2f}")
        
        with col3:
            # Total transactions
            st.metric("Total Transactions", len(filtered_df))

if __name__ == "__main__":
    main()