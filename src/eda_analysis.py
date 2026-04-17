"""
Expense Tracker App - Exploratory Data Analysis & Visualization
Analyzes spending patterns and generates insights
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import sys
import io

# Fix for Windows console encoding issues
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Set style for professional plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Configure matplotlib for better visuals
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 12
plt.rcParams['axes.titlesize'] = 16
plt.rcParams['axes.labelsize'] = 12

def load_cleaned_data(file_path='../data/cleaned_expenses.csv'):
    """
    Load the cleaned dataset
    """
    print("Loading cleaned data...")
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
    print(f"[OK] Loaded {len(df)} records")
    return df

def create_category_bar_chart(df):
    """
    Bar chart: Total amount by category
    """
    print("\nCreating Category Bar Chart...")
    
    # Calculate totals by category
    category_totals = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Create bars with gradient colors
    colors = plt.cm.viridis(np.linspace(0, 1, len(category_totals)))
    bars = ax.bar(range(len(category_totals)), category_totals.values, color=colors)
    
    # Add value labels on top of bars
    for bar, value in zip(bars, category_totals.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000,
                f'Rs.{value:,.0f}', ha='center', va='bottom', fontsize=10, rotation=0)
    
    # Customize chart
    ax.set_xlabel('Category', fontsize=12, fontweight='bold')
    ax.set_ylabel('Total Amount (Rs.)', fontsize=12, fontweight='bold')
    ax.set_title('Total Spending by Category', fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(range(len(category_totals)))
    ax.set_xticklabels(category_totals.index, rotation=45, ha='right')
    
    # Add grid
    ax.grid(axis='y', alpha=0.3)
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    plt.savefig('../images/category_bar_chart.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("[OK] Saved: category_bar_chart.png")
    
    return category_totals

def create_pie_chart(df):
    """
    Pie chart: Expense distribution (excluding Income categories)
    """
    print("\nCreating Expense Distribution Pie Chart...")
    
    # Filter only expenses
    expenses = df[df['Type'] == 'Expense']
    
    if expenses.empty:
        print("No expense data found for pie chart")
        return None
    
    category_expenses = expenses.groupby('Category')['Amount'].sum()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 10))
    
    # Create pie chart with percentage labels
    wedges, texts, autotexts = ax.pie(category_expenses.values, 
                                        labels=category_expenses.index,
                                        autopct='%1.1f%%',
                                        startangle=90,
                                        explode=[0.02] * len(category_expenses),
                                        shadow=True)
    
    # Style the text
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')
    
    for text in texts:
        text.set_fontsize(11)
        text.set_fontweight('bold')
    
    ax.set_title('Expense Distribution by Category', fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('../images/expense_pie_chart.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("[OK] Saved: expense_pie_chart.png")
    
    return category_expenses

def create_monthly_trend_chart(df):
    """
    Line chart: Monthly income vs expense trend
    """
    print("\nCreating Monthly Trend Chart...")
    
    # Group by month
    df['Month_Num'] = df['Date'].dt.month
    monthly_expense = df[df['Type'] == 'Expense'].groupby('Month_Num')['Amount'].sum()
    monthly_income = df[df['Type'] == 'Income'].groupby('Month_Num')['Amount'].sum()
    
    # Fill missing months with 0
    all_months = range(1, 13)
    monthly_expense = monthly_expense.reindex(all_months, fill_value=0)
    monthly_income = monthly_income.reindex(all_months, fill_value=0)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 6))
    
    # Plot lines
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    ax.plot(monthly_expense.index, monthly_expense.values, 
            marker='o', linewidth=2.5, markersize=8, label='Expenses', color='#e74c3c')
    ax.plot(monthly_income.index, monthly_income.values, 
            marker='s', linewidth=2.5, markersize=8, label='Income', color='#2ecc71')
    
    # Fill area between
    ax.fill_between(monthly_expense.index, monthly_expense.values, monthly_income.values,
                    where=(monthly_income.values > monthly_expense.values),
                    color='#2ecc71', alpha=0.2, label='Savings')
    ax.fill_between(monthly_expense.index, monthly_expense.values, monthly_income.values,
                    where=(monthly_income.values <= monthly_expense.values),
                    color='#e74c3c', alpha=0.2, label='Deficit')
    
    # Customize
    ax.set_xlabel('Month', fontsize=12, fontweight='bold')
    ax.set_ylabel('Amount (Rs.)', fontsize=12, fontweight='bold')
    ax.set_title('Monthly Income vs Expense Trend', fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(months)
    ax.legend(loc='upper left', fontsize=11)
    ax.grid(True, alpha=0.3)
    
    # Add value labels (only for non-zero values to avoid clutter)
    for i, (x, y) in enumerate(zip(monthly_expense.index, monthly_expense.values)):
        if y > 0:
            ax.annotate(f'Rs.{y:,.0f}', (x, y), textcoords="offset points", xytext=(0,10), ha='center', fontsize=8)
    
    for i, (x, y) in enumerate(zip(monthly_income.index, monthly_income.values)):
        if y > 0:
            ax.annotate(f'Rs.{y:,.0f}', (x, y), textcoords="offset points", xytext=(0,10), ha='center', fontsize=8)
    
    plt.tight_layout()
    plt.savefig('../images/monthly_trend.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("[OK] Saved: monthly_trend.png")
    
    return monthly_expense, monthly_income

def create_weekday_analysis(df):
    """
    Weekday spending pattern
    """
    print("\nCreating Weekday Analysis...")
    
    weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    weekday_spending = df[df['Type'] == 'Expense'].groupby('Weekday')['Amount'].sum()
    weekday_spending = weekday_spending.reindex(weekday_order, fill_value=0)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Create bar chart
    colors = ['#3498db' if day not in ['Saturday', 'Sunday'] else '#e74c3c' for day in weekday_order]
    bars = ax.bar(range(len(weekday_spending)), weekday_spending.values, color=colors)
    
    # Add value labels
    for bar, value in zip(bars, weekday_spending.values):
        if value > 0:
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
                    f'Rs.{value:,.0f}', ha='center', va='bottom', fontsize=10)
    
    ax.set_xlabel('Day of Week', fontsize=12, fontweight='bold')
    ax.set_ylabel('Total Spending (Rs.)', fontsize=12, fontweight='bold')
    ax.set_title('Spending Pattern by Weekday', fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(range(7))
    ax.set_xticklabels(weekday_order, rotation=45, ha='right')
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('../images/weekday_spending.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("[OK] Saved: weekday_spending.png")
    
    return weekday_spending

def create_top_expenses_chart(df):
    """
    Top 10 highest expenses
    """
    print("\nCreating Top Expenses Chart...")
    
    top_expenses = df[df['Type'] == 'Expense'].nlargest(10, 'Amount')[['Date', 'Category', 'Description', 'Amount']]
    
    if top_expenses.empty:
        print("No expense data found")
        return None
    
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Create horizontal bar chart
    y_pos = range(len(top_expenses))
    labels = [f"{row['Date'].strftime('%b %d')} - {row['Description'][:20]}" for _, row in top_expenses.iterrows()]
    colors = plt.cm.RdYlGn_r(np.linspace(0, 1, len(top_expenses)))
    
    bars = ax.barh(y_pos, top_expenses['Amount'].values, color=colors)
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, top_expenses['Amount'].values)):
        ax.text(value + 100, bar.get_y() + bar.get_height()/2, 
                f'Rs.{value:,.0f}', va='center', fontsize=10)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels)
    ax.set_xlabel('Amount (Rs.)', fontsize=12, fontweight='bold')
    ax.set_title('Top 10 Highest Expenses', fontsize=16, fontweight='bold', pad=20)
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('../images/top_expenses.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("[OK] Saved: top_expenses.png")
    
    return top_expenses

def generate_insights(df, category_totals, monthly_expense, monthly_income):
    """
    Generate actionable insights from the data
    """
    print("\n" + "=" * 60)
    print("KEY INSIGHTS & RECOMMENDATIONS")
    print("=" * 60)
    
    insights = []
    
    # 1. Highest spending category (excluding income categories for expense insights)
    expense_categories = df[df['Type'] == 'Expense'].groupby('Category')['Amount'].sum()
    if not expense_categories.empty:
        top_category = expense_categories.index[0]
        top_amount = expense_categories.iloc[0]
        insights.append(f"[HIGHEST SPENDING] Your highest spending category is '{top_category}' with Rs.{top_amount:,.2f} total.")
    else:
        insights.append("[HIGHEST SPENDING] No expense data available.")
    
    # 2. Monthly savings analysis
    avg_expense = monthly_expense.mean()
    avg_income = monthly_income.mean()
    avg_savings = avg_income - avg_expense
    
    if avg_savings > 0:
        insights.append(f"[SAVINGS] You save an average of Rs.{avg_savings:,.2f} per month.")
    else:
        insights.append(f"[DEFICIT] You have a monthly deficit of Rs.{abs(avg_savings):,.2f}. Consider reducing expenses.")
    
    # 3. Best and worst months
    savings_by_month = monthly_income - monthly_expense
    if not savings_by_month.empty and savings_by_month.sum() > 0:
        best_month_num = savings_by_month.idxmax()
        worst_month_num = savings_by_month.idxmin()
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        insights.append(f"[BEST MONTH] Best month for savings: {months[best_month_num-1] if best_month_num <= 12 else 'N/A'}")
        insights.append(f"[WORST MONTH] Month with highest spending: {months[worst_month_num-1] if worst_month_num <= 12 else 'N/A'}")
    
    # 4. High-value transactions
    if 'Is_High_Value' in df.columns:
        high_value_count = df['Is_High_Value'].sum()
        if high_value_count > 0:
            insights.append(f"[HIGH VALUE] You have {high_value_count} high-value transactions (top 10% of all expenses).")
    
    # 5. Weekend vs weekday spending
    weekend_spending = df[(df['Type'] == 'Expense') & (df['Weekday'].isin(['Saturday', 'Sunday']))]['Amount'].sum()
    weekday_spending = df[(df['Type'] == 'Expense') & (~df['Weekday'].isin(['Saturday', 'Sunday']))]['Amount'].sum()
    total_expense = weekend_spending + weekday_spending
    
    if total_expense > 0:
        weekend_percentage = (weekend_spending / total_expense) * 100
        if weekend_percentage > 40:
            insights.append(f"[WEEKEND SPENDING] Your weekend spending (Rs.{weekend_spending:,.2f}) is {weekend_percentage:.1f}% of total expenses. Consider planning weekend activities better.")
    
    # 6. Top spending category recommendation
    if not expense_categories.empty:
        top_category = expense_categories.index[0]
        top_percentage = (expense_categories.iloc[0] / total_expense) * 100 if total_expense > 0 else 0
        if top_percentage > 30:
            insights.append(f"[RECOMMENDATION] '{top_category}' takes up {top_percentage:.1f}% of your expenses. Look for ways to reduce this.")
    
    # Print insights without emojis for Windows compatibility
    print("\n" + "-" * 40)
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight}")
    print("-" * 40)
    
    # Save insights to file (handle encoding properly)
    try:
        with open('../outputs/insights.txt', 'w', encoding='utf-8') as f:
            f.write("EXPENSE TRACKER - INSIGHTS REPORT\n")
            f.write("=" * 40 + "\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 40 + "\n\n")
            for insight in insights:
                f.write(f"• {insight}\n")
        print("\n[OK] Insights saved to: outputs/insights.txt")
    except Exception as e:
        print(f"Could not save insights file: {e}")
        # Try without encoding parameter as fallback
        with open('../outputs/insights.txt', 'w') as f:
            f.write("EXPENSE TRACKER - INSIGHTS REPORT\n")
            f.write("=" * 40 + "\n\n")
            for insight in insights:
                # Remove any problematic characters
                clean_insight = insight.encode('ascii', 'ignore').decode('ascii')
                f.write(f"• {clean_insight}\n")
        print("\n[OK] Insights saved to: outputs/insights.txt (with ASCII encoding)")
    
    return insights

def create_income_vs_expense_chart(df):
    """
    Create income vs expense comparison chart
    """
    print("\nCreating Income vs Expense Comparison...")
    
    # Calculate totals
    total_income = df[df['Type'] == 'Income']['Amount'].sum()
    total_expense = df[df['Type'] == 'Expense']['Amount'].sum()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(8, 6))
    
    categories = ['Income', 'Expense']
    values = [total_income, total_expense]
    colors = ['#2ecc71', '#e74c3c']
    
    bars = ax.bar(categories, values, color=colors, width=0.5)
    
    # Add value labels
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000,
                f'Rs.{value:,.0f}', ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    ax.set_ylabel('Amount (Rs.)', fontsize=12, fontweight='bold')
    ax.set_title('Total Income vs Expense', fontsize=16, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('../images/income_vs_expense.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("[OK] Saved: income_vs_expense.png")
    
    return total_income, total_expense

def main():
    """
    Main execution function
    """
    print("\n" + "=" * 60)
    print("EXPENSE TRACKER - EDA & VISUALIZATION")
    print("=" * 60)
    
    # Load data
    df = load_cleaned_data()
    
    # Create visualizations
    category_totals = create_category_bar_chart(df)
    category_expenses = create_pie_chart(df)
    monthly_expense, monthly_income = create_monthly_trend_chart(df)
    weekday_spending = create_weekday_analysis(df)
    top_expenses = create_top_expenses_chart(df)
    total_income, total_expense = create_income_vs_expense_chart(df)
    
    # Generate insights
    insights = generate_insights(df, category_totals, monthly_expense, monthly_income)
    
    # Print summary statistics
    print("\n" + "=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)
    
    print(f"\nTotal Income: Rs.{total_income:,.2f}")
    print(f"Total Expenses: Rs.{total_expense:,.2f}")
    print(f"Net Savings: Rs.{(total_income - total_expense):,.2f}")
    
    if total_income > 0:
        savings_rate = (total_income - total_expense) / total_income * 100
        print(f"Savings Rate: {savings_rate:.1f}%")
    
    print(f"\nDate Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"Total Categories: {df['Category'].nunique()}")
    print(f"Total Transactions: {len(df)}")
    
    print("\n" + "=" * 60)
    print("EDA & VISUALIZATION COMPLETED!")
    print("Check the 'images' folder for all charts")
    print("=" * 60)
    
    return df

if __name__ == "__main__":
    try:
        df = main()
    except Exception as e:
        print(f"\nError: {e}")
        print("\nTip: Make sure you have run 'python create_dataset.py' and 'python data_cleaning.py' first.")
        sys.exit(1)