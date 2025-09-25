# 🏦 Personal Finance Dashboard

A comprehensive command-line application for personal finance management that integrates all key Python concepts with real-world financial analysis.

## 🌟 Features

### 📊 Core Functionality
- **CSV Transaction Import**: Read and categorize bank/credit card transactions
- **Cash Flow Analysis**: Calculate monthly income, expenses, and net flow
- **Net Worth Tracking**: Monitor assets, liabilities, and net worth over time
- **Investment Portfolio**: Track stocks with real-time price updates
- **Goal Tracking**: Set and monitor progress towards financial goals
- **Comprehensive Reporting**: Generate detailed reports and visualizations

### 🐍 Python Concepts Demonstrated
- **File I/O**: CSV reading, JSON data persistence, report generation
- **Data Structures**: Lists, dictionaries, classes, complex data manipulation
- **Object-Oriented Programming**: Modular design with specialized classes
- **Error Handling**: Robust exception handling throughout
- **Date/Time Processing**: Transaction dating, goal deadlines, historical analysis
- **HTTP Requests**: Stock price fetching from financial APIs
- **Data Visualization**: Charts and graphs using matplotlib
- **Command-Line Interface**: Argument parsing and user interaction

### 💰 Financial Features
- **Automatic Categorization**: Smart transaction categorization
- **Cash Flow Analysis**: Income vs expenses tracking
- **Investment Performance**: Real-time portfolio valuation
- **Goal Progress**: Visual progress tracking with deadlines
- **Net Worth Trends**: Historical wealth tracking
- **Tax Summary**: Basic tax-relevant transaction summaries

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd personal_finance_dashboard

# Install required packages
pip install -r requirements.txt

# Run initial setup (creates sample data)
python setup.py
```

### 2. Web Application (Recommended)

Launch the Flask web interface:
```bash
python start_web.py
```

Or run directly:
```bash
cd web_app
python app.py
```

The web application will be available at: **http://localhost:5000**

**Web Features:**
- 📊 Interactive dashboard with real-time charts
- 📤 Upload CSV transactions via web interface
- 💰 Add/manage assets, liabilities, investments, and goals
- 📄 Generate and download reports
- 📱 Mobile-responsive design
- 🎨 Modern Bootstrap UI

### 3. Command Line Interface

```bash
# Run complete dashboard analysis
python main.py

# Run with visualizations
python main.py --create-charts

# Import your own transactions
python main.py --import-csv your_transactions.csv

# Add an investment
python main.py --add-investment AAPL 10 150.00

# Set a financial goal
python main.py --add-goal "Emergency Fund" 10000 2024-12-31

# Update net worth
python main.py --update-net-worth 100000 25000
```

### 3. Sample Output

```
════════════════════════════════════════════════════════════
🏦 PERSONAL FINANCE DASHBOARD 💰
════════════════════════════════════════════════════════════
📊 Comprehensive Financial Analysis & Tracking
📅 Report Generated: 2024-09-25 10:30:15
════════════════════════════════════════════════════════════

💸 CASH FLOW ANALYSIS (Last 6 months)
──────────────────────────────────────────────────────────
2024-04: Income: $6,000.00 | Expenses: $2,847.00 | Net: $3,153.00 🟢
2024-05: Income: $5,628.00 | Expenses: $2,690.00 | Net: $2,938.00 🟢
2024-06: Income: $6,400.00 | Expenses: $2,883.00 | Net: $3,517.00 🟢
2024-07: Income: $5,552.00 | Expenses: $3,045.00 | Net: $2,507.00 🟢
2024-08: Income: $5,630.00 | Expenses: $2,957.00 | Net: $2,673.00 🟢
2024-09: Income: $5,600.00 | Expenses: $2,487.00 | Net: $3,113.00 🟢

📈 Total Income: $34,810.00
📉 Total Expenses: $16,909.00
💰 Net Cash Flow: $17,901.00

🏷️  SPENDING CATEGORIES
──────────────────────────────────────────────────────────
Housing             : $  7,200.00 ( 42.6%)
Food                : $  2,845.00 ( 16.8%)
Transportation      : $  2,163.00 ( 12.8%)
Bills               : $  1,635.00 (  9.7%)
Shopping            : $  1,524.00 (  9.0%)
Healthcare          : $    905.00 (  5.4%)
Entertainment       : $    637.00 (  3.8%)
TOTAL               : $ 16,909.00 (100.0%)

📊 NET WORTH TRACKING
──────────────────────────────────────────────────────────
Current Net Worth: $60,000.00
Previous Net Worth: $58,000.00
Change: $2,000.00 (+3.4%) 📈

📈 INVESTMENT PORTFOLIO
──────────────────────────────────────────────────────────
Symbol     Shares     Cost Basis   Current     Value       Gain/Loss      
───────────────────────────────────────────────────────────────────────────
AAPL       10.00      $145.50      $175.23     $1,752.30   $297.30(+20.4%) 🟢
GOOGL      5.00       $2750.00     $2821.45    $14,107.25  $357.25(+2.6%) 🟢
SPY        20.00      $425.00      $438.21     $8,764.20   $264.20(+3.1%) 🟢
TSLA       8.00       $220.00      $195.67     $1,565.36   -$195.64(-11.1%) 🔴
MSFT       15.00      $310.00      $334.78     $5,021.70   $371.70(+8.0%) 🟢

Total Portfolio Value: $31,210.81
Total Cost Basis: $30,115.00
Total Gain/Loss: $1,095.81 (+3.6%)

🎯 FINANCIAL GOALS
──────────────────────────────────────────────────────────

Emergency Fund 🟡
  Target: $10,000.00 by 2024-12-31
  Current: $6,500.00 (65.0%)
  Remaining: $3,500.00
  Monthly needed: $1,166.67

Vacation Fund 🟢
  Target: $5,000.00 by 2024-08-15
  Current: $2,200.00 (44.0%)
  Remaining: $2,800.00
  Monthly needed: $933.33
```

## 📁 Project Structure

```
personal_finance_dashboard/
├── main.py                     # Main application entry point
├── setup.py                    # Initial setup and sample data creation
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── modules/                    # Core application modules
│   ├── transaction_processor.py    # CSV import and categorization
│   ├── net_worth_tracker.py       # Assets/liabilities tracking
│   ├── investment_tracker.py      # Portfolio management
│   ├── goal_tracker.py            # Financial goals tracking
│   ├── report_generator.py        # Report generation
│   └── data_visualizer.py         # Charts and graphs
│
├── data/                       # Data storage directory
│   ├── sample_transactions.csv    # Sample transaction data
│   ├── transactions.json          # Processed transactions
│   ├── net_worth_history.json     # Net worth historical data
│   ├── portfolio.json             # Investment portfolio
│   ├── financial_goals.json       # Financial goals
│   ├── assets.json                # Asset breakdown
│   ├── liabilities.json           # Liability breakdown
│   └── config.json                # Application configuration
│
└── reports/                    # Generated reports and charts
    ├── financial_summary_*.md     # Comprehensive reports
    ├── financial_data_*.json      # Data exports
    └── *.png                      # Generated charts
```

## 📊 Data Visualization

The dashboard creates various charts and visualizations:

- **Cash Flow Chart**: Monthly income vs expenses bar chart
- **Spending Categories**: Pie chart of expense categories
- **Net Worth Trend**: Line chart showing wealth growth over time
- **Portfolio Performance**: Investment allocation and performance charts
- **Goals Progress**: Horizontal bar chart of goal completion
- **Dashboard Overview**: Comprehensive multi-panel overview

## 🔧 Advanced Usage

### Custom Transaction Import

The system can import CSV files with various formats. Common column names are automatically detected:

```python
# Supported column variations:
# Date: 'date', 'Date', 'Transaction Date', 'trans_date'
# Description: 'description', 'Description', 'Memo', 'Details'
# Amount: 'amount', 'Amount', 'debit', 'credit'
```

### Investment Tracking

Add investments and track performance:

```bash
# Add individual stocks
python main.py --add-investment AAPL 10 150.00
python main.py --add-investment MSFT 5 300.00

# The system will fetch current prices and calculate gains/losses
```

### Goal Management

Set and track financial goals:

```bash
# Add a new goal
python main.py --add-goal "House Down Payment" 50000 2025-12-31

# Goals automatically calculate:
# - Progress percentage
# - Remaining amount
# - Monthly savings needed
# - Days remaining
```

### Net Worth Tracking

Update your assets and liabilities:

```bash
# Simple total update
python main.py --update-net-worth 100000 25000

# Or edit individual categories in the data files:
# - data/assets.json (cash, investments, real estate, etc.)
# - data/liabilities.json (credit cards, loans, mortgage, etc.)
```

## 📈 Report Features

### Markdown Reports
- Comprehensive financial summary
- Executive overview with key metrics
- Detailed breakdowns by category
- Historical trend analysis
- Personalized recommendations

### JSON Data Export
- Raw data in structured format
- Easy integration with other tools
- Data backup and portability

### Visual Charts
- Publication-ready PNG charts
- Multiple chart types and layouts
- Professional styling and formatting

## 🎯 Learning Objectives

This project demonstrates:

1. **File I/O Operations**
   - CSV reading with multiple format support
   - JSON data persistence
   - Report file generation

2. **Data Structures & Algorithms**
   - Complex nested dictionaries
   - List comprehensions and filtering
   - Data aggregation and analysis

3. **Object-Oriented Design**
   - Modular class architecture
   - Inheritance and composition
   - Encapsulation and data hiding

4. **Error Handling**
   - Try-catch blocks throughout
   - Graceful degradation
   - User-friendly error messages

5. **External API Integration**
   - HTTP requests for stock prices
   - JSON response parsing
   - Caching and rate limiting

6. **Data Visualization**
   - Matplotlib chart creation
   - Multiple chart types
   - Professional formatting

7. **Command-Line Interface**
   - Argument parsing
   - Help documentation
   - User interaction patterns

## 🔮 Extension Ideas

1. **Database Integration**: Replace JSON files with SQLite
2. **Web Interface**: Create a Flask/Django web version
3. **Mobile App**: React Native or Flutter mobile app
4. **Advanced Analytics**: Machine learning predictions
5. **Multi-Currency**: Support for international currencies
6. **Bank Integration**: Direct bank API connections
7. **Tax Optimization**: Advanced tax planning features
8. **Budget Planning**: Automated budget creation
9. **Bill Reminders**: Payment due date tracking
10. **Investment Analysis**: Portfolio optimization algorithms

## 🤝 Contributing

This is an educational project, but improvements are welcome:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is created for educational purposes. Feel free to use and modify as needed.

## 🆘 Troubleshooting

### Common Issues

1. **Missing Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **CSV Import Errors**
   - Check CSV format and column names
   - Ensure dates are in supported formats
   - Verify file encoding (UTF-8 recommended)

3. **Chart Generation Errors**
   - Install matplotlib: `pip install matplotlib`
   - For headless systems, ensure proper backend configuration

4. **Stock Price Fetching**
   - Internet connection required
   - Some symbols may not be available
   - Uses demo data if API fails

### Getting Help

1. Check the error messages in the console
2. Review the sample data format
3. Ensure all required files are present
4. Verify Python version compatibility (3.7+)

---

**Happy Financial Tracking! 💰📊**