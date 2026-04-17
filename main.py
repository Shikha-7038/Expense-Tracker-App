#!/usr/bin/env python3
"""
Expense Tracker App - Main Orchestration File
Run this file to execute the complete project workflow

Usage:
    python main.py              # Run full pipeline
    python main.py --step 1     # Run specific step only
    python main.py --help       # Show help
"""

import os
import sys
import subprocess
import argparse
#import io
from datetime import datetime

# ============================================
# CONFIGURATION
# ============================================

#if sys.platform == 'win32':
 #   sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
  #  sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(PROJECT_ROOT, 'src')
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
IMAGES_DIR = os.path.join(PROJECT_ROOT, 'images')
OUTPUTS_DIR = os.path.join(PROJECT_ROOT, 'outputs')

# Required directories
REQUIRED_DIRS = [DATA_DIR, IMAGES_DIR, OUTPUTS_DIR, SRC_DIR]

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"{Colors.HEADER}{Colors.BOLD}{text:^70}{Colors.END}")
    print("=" * 70 + "\n")

def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")

def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}❌ {text}{Colors.END}")

def print_info(text):
    """Print info message"""
    print(f"{Colors.BLUE}ℹ️ {text}{Colors.END}")

def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠️ {text}{Colors.END}")

def check_environment():
    """Check if Python environment is properly set up"""
    print_header("🔧 ENVIRONMENT CHECK")
    
    issues = []
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major >= 3 and python_version.minor >= 8:
        print_success(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    else:
        print_error(f"Python 3.8+ required. You have {python_version.major}.{python_version.minor}")
        issues.append("python_version")
    
    # Check required directories
    for dir_path in REQUIRED_DIRS:
        if not os.path.exists(dir_path):
            os.makedirs(dir_path, exist_ok=True)
            print_success(f"Created directory: {dir_path}")
        else:
            print_info(f"Directory exists: {dir_path}")
    
    # Check required libraries
    required_libraries = ['pandas', 'numpy', 'matplotlib', 'seaborn', 'streamlit']
    missing_libs = []
    
    for lib in required_libraries:
        try:
            __import__(lib)
            print_success(f"Library found: {lib}")
        except ImportError:
            print_error(f"Library missing: {lib}")
            missing_libs.append(lib)
    
    if missing_libs:
        print_warning(f"Missing libraries: {', '.join(missing_libs)}")
        print_info("Run: pip install -r requirements.txt")
        issues.append("missing_libraries")
    
    if issues:
        print_warning("\nSome issues found. Please fix them before running the full pipeline.")
        return False
    
    print_success("\nEnvironment check passed!")
    return True

def run_script(script_name, description):
    """Run a Python script and handle errors"""
    print_header(f"📋 {description}")
    
    script_path = os.path.join(SRC_DIR, script_name)
    
    if not os.path.exists(script_path):
        print_error(f"Script not found: {script_path}")
        return False
    
    try:
        # Run the script
        result = subprocess.run(
            [sys.executable, script_path],
            cwd=SRC_DIR,
            capture_output=False,
            text=True
        )
        
        if result.returncode == 0:
            print_success(f"Completed: {description}")
            return True
        else:
            print_error(f"Failed: {description}")
            return False
            
    except Exception as e:
        print_error(f"Error running {script_name}: {str(e)}")
        return False

def step1_generate_data():
    """Step 1: Generate synthetic dataset"""
    return run_script('create_dataset.py', 'STEP 1: Generating Synthetic Dataset')

def step2_clean_data():
    """Step 2: Clean and preprocess data"""
    return run_script('data_cleaning.py', 'STEP 2: Data Cleaning & Preprocessing')

def step3_eda_analysis():
    """Step 3: EDA and Visualization"""
    return run_script('eda_analysis.py', 'STEP 3: Exploratory Data Analysis & Visualization')

def step4_run_dashboard():
    """Step 4: Run Streamlit Dashboard"""
    print_header("🚀 STEP 4: Launching Streamlit Dashboard")
    
    dashboard_path = os.path.join(SRC_DIR, 'app.py')
    
    if not os.path.exists(dashboard_path):
        print_error(f"Dashboard not found: {dashboard_path}")
        return False
    
    print_info("Starting Streamlit dashboard...")
    print_info("Once started, open your browser to the URL shown below")
    print_info("Press Ctrl+C to stop the dashboard\n")
    
    try:
        # Run streamlit
        result = subprocess.run(
            [sys.executable, '-m', 'streamlit', 'run', dashboard_path],
            cwd=PROJECT_ROOT
        )
        return result.returncode == 0
    except KeyboardInterrupt:
        print_info("\nDashboard stopped by user")
        return True
    except Exception as e:
        print_error(f"Error running dashboard: {str(e)}")
        return False

def show_summary():
    """Show project summary and outputs"""
    print_header("📊 PROJECT SUMMARY")
    
    # Check data files
    data_files = {
        'Raw Data': os.path.join(DATA_DIR, 'expenses.csv'),
        'Cleaned Data': os.path.join(DATA_DIR, 'cleaned_expenses.csv')
    }
    
    for name, path in data_files.items():
        if os.path.exists(path):
            size = os.path.getsize(path) / 1024  # KB
            print_success(f"{name}: {path} ({size:.1f} KB)")
        else:
            print_warning(f"{name}: Not found")
    
    # Check images
    if os.path.exists(IMAGES_DIR):
        images = [f for f in os.listdir(IMAGES_DIR) if f.endswith(('.png', '.jpg', '.jpeg'))]
        if images:
            print_success(f"\n📸 Generated Images ({len(images)} files):")
            for img in images:
                print(f"   - {img}")
        else:
            print_warning("\n📸 No images found in images/ directory")
    
    # Check insights
    insights_file = os.path.join(OUTPUTS_DIR, 'insights.txt')
    if os.path.exists(insights_file):
        print_success(f"\n💡 Insights saved to: {insights_file}")
        
        # Show preview of insights
        with open(insights_file, 'r') as f:
            lines = f.readlines()
            if len(lines) > 1:
                print_info("\nInsights Preview:")
                for line in lines[1:4]:  # Show first few insights
                    print(f"   {line.strip()}")
    
    print_header("🎉 PROJECT READY!")
    print_info("To launch the dashboard anytime, run:")
    print(f"   {Colors.BOLD}streamlit run src/app.py{Colors.END}\n")
    print_info("To generate fresh data and analysis, run:")
    print(f"   {Colors.BOLD}python main.py{Colors.END}")

def run_full_pipeline():
    """Run the complete project pipeline"""
    print_header("💰 EXPENSE TRACKER APP - FULL PIPELINE")
    print_info(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print_info(f"Project root: {PROJECT_ROOT}")
    
    # Track progress
    steps = [
        ("Generating Dataset", step1_generate_data),
        ("Cleaning Data", step2_clean_data),
        ("EDA & Visualization", step3_eda_analysis),
    ]
    
    completed_steps = 0
    failed_step = None
    
    for step_name, step_func in steps:
        print_info(f"\n▶️ Running: {step_name}")
        
        if step_func():
            completed_steps += 1
        else:
            failed_step = step_name
            break
    
    # Show summary
    if failed_step:
        print_error(f"\nPipeline failed at: {failed_step}")
        print_info("Please fix the issue and try again.")
        return False
    
    print_success(f"\n✅ Pipeline completed successfully! ({completed_steps}/{len(steps)} steps)")
    
    # Ask if user wants to launch dashboard
    print_info("\n" + "=" * 50)
    response = input(f"{Colors.YELLOW}Launch Streamlit dashboard now? (y/n): {Colors.END}")
    
    if response.lower() == 'y':
        step4_run_dashboard()
    
    show_summary()
    return True

def show_help():
    """Display help information"""
    print_header("💰 EXPENSE TRACKER APP - HELP")
    print("""
    USAGE:
        python main.py               Run complete pipeline
        python main.py --step 1      Generate dataset only
        python main.py --step 2      Clean data only
        python main.py --step 3      Run EDA only
        python main.py --step 4      Launch dashboard only
        python main.py --summary     Show project summary
        python main.py --check       Check environment only
        python main.py --help        Show this help message
    
    EXAMPLES:
        # First time setup - generate and analyze everything
        python main.py
        
        # Only clean data after manual edits
        python main.py --step 2
        
        # Just view the dashboard
        python main.py --step 4
        
        # Check if everything is installed correctly
        python main.py --check
    
    OUTPUTS:
        data/expenses.csv            - Raw generated data
        data/cleaned_expenses.csv    - Processed clean data
        images/*.png                 - All generated charts
        outputs/insights.txt         - Text insights report
    
    DASHBOARD:
        After running the pipeline, access the dashboard at:
        http://localhost:8501
    """)

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Expense Tracker App - Main Orchestration',
        add_help=False
    )
    parser.add_argument('--step', type=int, choices=[1, 2, 3, 4], 
                        help='Run specific step only')
    parser.add_argument('--summary', action='store_true',
                        help='Show project summary')
    parser.add_argument('--check', action='store_true',
                        help='Check environment only')
    parser.add_argument('--help', action='store_true',
                        help='Show help message')
    
    args = parser.parse_args()
    
    # Handle help
    if args.help:
        show_help()
        return
    
    # Handle check only
    if args.check:
        check_environment()
        return
    
    # Handle summary only
    if args.summary:
        show_summary()
        return
    
    # Handle specific steps
    if args.step:
        if args.step == 1:
            success = step1_generate_data()
        elif args.step == 2:
            success = step2_clean_data()
        elif args.step == 3:
            success = step3_eda_analysis()
        elif args.step == 4:
            success = step4_run_dashboard()
        else:
            print_error("Invalid step number")
            sys.exit(1)
        
        sys.exit(0 if success else 1)
    
    # Run full pipeline
    print_header("🚀 EXPENSE TRACKER APP")
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║  This application will:                                        ║
    ║  1. Generate synthetic expense data                           ║
    ║  2. Clean and preprocess the data                             ║
    ║  3. Perform EDA and generate visualizations                   ║
    ║  4. (Optional) Launch interactive dashboard                   ║
    ║                                                               ║
    ║  All outputs will be saved to:                                ║
    ║  - data/          (CSV files)                                 ║
    ║  - images/        (Charts)                                    ║
    ║  - outputs/       (Insights)                                  ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    
    # First check environment
    if not check_environment():
        print_warning("\nEnvironment check failed. Please install missing dependencies.")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            print_info("Exiting. Run 'pip install -r requirements.txt' to install dependencies.")
            sys.exit(1)
    
    # Run the pipeline
    success = run_full_pipeline()
    
    # Final message
    if success:
        print_header("🎉 THANK YOU FOR USING EXPENSE TRACKER APP!")
        print_info("Don't forget to:")
        print("   1. Take screenshots of the dashboard")
        print("   2. Upload all files to GitHub")
        print("   3. Update the README with your screenshots")
        print("\n   Good luck with your placements! 🚀")
    else:
        print_header("❌ PIPELINE FAILED")
        print_info("Please check the error messages above and try again.")
        print_info("For help, run: python main.py --help")

if __name__ == "__main__":
    main()