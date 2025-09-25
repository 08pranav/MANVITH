#!/usr/bin/env python3
"""
Setup script for Personal Finance Dashboard
Initializes the dashboard with sample data and creates necessary files.
"""

import os
import sys
import json
from datetime import datetime, timedelta

# Add modules directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

from transaction_processor import TransactionProcessor
from net_worth_tracker import NetWorthTracker
from investment_tracker import InvestmentTracker
from goal_tracker import GoalTracker


def setup_dashboard():
    """Initialize the dashboard with sample data."""
    print("🏦 Setting up Personal Finance Dashboard...")
    
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    # Initialize components
    transaction_processor = TransactionProcessor(data_dir)
    net_worth_tracker = NetWorthTracker(data_dir)
    investment_tracker = InvestmentTracker(data_dir)
    goal_tracker = GoalTracker(data_dir)
    
    print("\n📂 1. Importing sample transactions...")
    try:
        sample_csv = os.path.join(data_dir, 'sample_transactions.csv')
        if os.path.exists(sample_csv):
            transactions = transaction_processor.import_from_csv(sample_csv)
            print(f"   ✅ Imported {len(transactions)} transactions")
        else:
            print("   ⚠️  Sample transactions file not found")
    except Exception as e:
        print(f"   ❌ Error importing transactions: {e}")
    
    print("\n💰 2. Setting up net worth data...")
    try:
        # Set up sample assets and liabilities
        net_worth_tracker.update_assets_liabilities(75000, 15000)
        
        # Create some historical net worth data
        today = datetime.now()
        for i in range(12, 0, -1):  # Last 12 months
            date = today - timedelta(days=i * 30)
            # Simulate growing net worth
            base_net_worth = 60000 + (12 - i) * 2000
            net_worth_tracker.record_net_worth(base_net_worth)
        
        # Record current net worth
        current_net_worth = net_worth_tracker.calculate_current_net_worth()
        net_worth_tracker.record_net_worth(current_net_worth)
        
        print(f"   ✅ Current net worth: ${current_net_worth:,.2f}")
    except Exception as e:
        print(f"   ❌ Error setting up net worth: {e}")
    
    print("\n📈 3. Adding sample investments...")
    try:
        # Add some sample investments
        sample_investments = [
            ('AAPL', 10, 145.50),
            ('GOOGL', 5, 2750.00),
            ('SPY', 20, 425.00),
            ('TSLA', 8, 220.00),
            ('MSFT', 15, 310.00)
        ]
        
        for symbol, shares, cost_basis in sample_investments:
            investment_tracker.add_investment(symbol, shares, cost_basis)
        
        print(f"   ✅ Added {len(sample_investments)} investments")
    except Exception as e:
        print(f"   ❌ Error adding investments: {e}")
    
    print("\n🎯 4. Creating sample financial goals...")
    try:
        # Add some sample goals
        sample_goals = [
            ("Emergency Fund", 10000, "2024-12-31", 6500),
            ("Vacation Fund", 5000, "2024-08-15", 2200),
            ("New Car Down Payment", 8000, "2025-03-01", 3100),
            ("Home Improvement", 15000, "2025-06-30", 4500)
        ]
        
        for name, target, date, current in sample_goals:
            goal_tracker.add_goal(name, target, date, current)
        
        print(f"   ✅ Created {len(sample_goals)} financial goals")
    except Exception as e:
        print(f"   ❌ Error creating goals: {e}")
    
    print("\n🔧 5. Creating configuration files...")
    try:
        # Create a simple config file
        config = {
            "dashboard_name": "Personal Finance Dashboard",
            "currency": "USD",
            "date_format": "%Y-%m-%d",
            "default_chart_months": 6,
            "auto_categorize": True,
            "created_date": datetime.now().isoformat(),
            "version": "1.0.0"
        }
        
        config_file = os.path.join(data_dir, 'config.json')
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        print("   ✅ Configuration file created")
    except Exception as e:
        print(f"   ❌ Error creating config: {e}")
    
    print("\n✨ Setup complete! You can now run the dashboard:")
    print("   python main.py                    # Full dashboard analysis")
    print("   python main.py --create-charts    # Include visualizations")
    print("   python main.py --help             # Show all options")
    print("\n📊 Sample data has been loaded. You can:")
    print("   - Import your own transactions with --import-csv")
    print("   - Add investments with --add-investment")
    print("   - Set goals with --add-goal")
    print("   - Update net worth with --update-net-worth")


if __name__ == "__main__":
    setup_dashboard()