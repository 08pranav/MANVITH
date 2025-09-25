#!/usr/bin/env python3
"""
Personal Finance Dashboard - Main Application
A comprehensive command-line application for personal finance management.

Features:
- CSV transaction import and categorization
- Monthly income/expense analysis
- Net worth tracking over time
- Investment portfolio tracking with real-time prices
- Financial goal tracking
- Comprehensive reporting and visualization
"""

import os
import sys
from datetime import datetime, timedelta
import argparse

# Add modules directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

from transaction_processor import TransactionProcessor
from net_worth_tracker import NetWorthTracker
from investment_tracker import InvestmentTracker
from report_generator import ReportGenerator
from goal_tracker import GoalTracker
from data_visualizer import DataVisualizer


class PersonalFinanceDashboard:
    """Main application class for the Personal Finance Dashboard."""
    
    def __init__(self):
        """Initialize the dashboard with all components."""
        self.data_dir = os.path.join(os.path.dirname(__file__), 'data')
        self.reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
        
        # Ensure directories exist
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.reports_dir, exist_ok=True)
        
        # Initialize components
        self.transaction_processor = TransactionProcessor(self.data_dir)
        self.net_worth_tracker = NetWorthTracker(self.data_dir)
        self.investment_tracker = InvestmentTracker(self.data_dir)
        self.goal_tracker = GoalTracker(self.data_dir)
        self.report_generator = ReportGenerator(self.reports_dir)
        self.visualizer = DataVisualizer(self.reports_dir)
    
    def display_banner(self):
        """Display application banner."""
        print("=" * 60)
        print("🏦 PERSONAL FINANCE DASHBOARD 💰")
        print("=" * 60)
        print("📊 Comprehensive Financial Analysis & Tracking")
        print(f"📅 Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
    
    def import_transactions(self, csv_file):
        """Import transactions from CSV file."""
        print(f"\n📂 Importing transactions from: {csv_file}")
        try:
            transactions = self.transaction_processor.import_from_csv(csv_file)
            print(f"✅ Successfully imported {len(transactions)} transactions")
            return transactions
        except Exception as e:
            print(f"❌ Error importing transactions: {e}")
            return []
    
    def analyze_cash_flow(self, months=6):
        """Analyze cash flow for specified months."""
        print(f"\n💸 CASH FLOW ANALYSIS (Last {months} months)")
        print("-" * 50)
        
        cash_flow = self.transaction_processor.get_monthly_cash_flow(months)
        total_income = sum(month['income'] for month in cash_flow.values())
        total_expenses = sum(month['expenses'] for month in cash_flow.values())
        net_cash_flow = total_income - total_expenses
        
        for month, data in cash_flow.items():
            net = data['income'] - data['expenses']
            status = "🟢" if net > 0 else "🔴" if net < 0 else "🟡"
            print(f"{month}: Income: ${data['income']:,.2f} | "
                  f"Expenses: ${data['expenses']:,.2f} | "
                  f"Net: ${net:,.2f} {status}")
        
        print("-" * 50)
        print(f"📈 Total Income: ${total_income:,.2f}")
        print(f"📉 Total Expenses: ${total_expenses:,.2f}")
        print(f"💰 Net Cash Flow: ${net_cash_flow:,.2f}")
        
        return cash_flow
    
    def analyze_spending_categories(self):
        """Analyze spending by categories."""
        print(f"\n🏷️  SPENDING CATEGORIES")
        print("-" * 50)
        
        categories = self.transaction_processor.get_spending_by_category()
        sorted_categories = sorted(categories.items(), key=lambda x: x[1], reverse=True)
        
        total_spending = sum(categories.values())
        
        for category, amount in sorted_categories:
            percentage = (amount / total_spending) * 100 if total_spending > 0 else 0
            print(f"{category:<20}: ${amount:>10,.2f} ({percentage:>5.1f}%)")
        
        print("-" * 50)
        print(f"{'TOTAL':<20}: ${total_spending:>10,.2f} (100.0%)")
        
        return categories
    
    def track_net_worth(self):
        """Track and display net worth over time."""
        print(f"\n📊 NET WORTH TRACKING")
        print("-" * 50)
        
        # Update current net worth
        current_net_worth = self.net_worth_tracker.calculate_current_net_worth()
        self.net_worth_tracker.record_net_worth(current_net_worth)
        
        # Get historical data
        history = self.net_worth_tracker.get_net_worth_history()
        
        if len(history) >= 2:
            previous = history[-2]['net_worth']
            current = history[-1]['net_worth']
            change = current - previous
            change_pct = (change / previous) * 100 if previous != 0 else 0
            trend = "📈" if change > 0 else "📉" if change < 0 else "➡️"
            
            print(f"Current Net Worth: ${current:,.2f}")
            print(f"Previous Net Worth: ${previous:,.2f}")
            print(f"Change: ${change:,.2f} ({change_pct:+.1f}%) {trend}")
        else:
            print(f"Current Net Worth: ${current_net_worth:,.2f}")
        
        # Show recent history
        print("\nRecent History:")
        for record in history[-5:]:
            date = record['date']
            net_worth = record['net_worth']
            print(f"  {date}: ${net_worth:,.2f}")
        
        return history
    
    def track_investments(self):
        """Track investment portfolio performance."""
        print(f"\n📈 INVESTMENT PORTFOLIO")
        print("-" * 50)
        
        # Get portfolio summary
        portfolio = self.investment_tracker.get_portfolio_summary()
        
        if not portfolio:
            print("No investments found. Add investments using the --add-investment option.")
            return {}
        
        total_value = 0
        total_cost = 0
        
        print(f"{'Symbol':<10} {'Shares':<10} {'Cost Basis':<12} {'Current':<12} {'Value':<12} {'Gain/Loss':<15}")
        print("-" * 75)
        
        for symbol, data in portfolio.items():
            shares = data['shares']
            cost_basis = data['cost_basis']
            current_price = self.investment_tracker.get_current_price(symbol)
            current_value = shares * current_price
            gain_loss = current_value - (shares * cost_basis)
            gain_loss_pct = (gain_loss / (shares * cost_basis)) * 100 if cost_basis > 0 else 0
            
            status = "🟢" if gain_loss > 0 else "🔴" if gain_loss < 0 else "🟡"
            
            print(f"{symbol:<10} {shares:<10.2f} ${cost_basis:<11.2f} ${current_price:<11.2f} "
                  f"${current_value:<11.2f} ${gain_loss:<7.2f}({gain_loss_pct:+.1f}%) {status}")
            
            total_value += current_value
            total_cost += shares * cost_basis
        
        total_gain_loss = total_value - total_cost
        total_gain_loss_pct = (total_gain_loss / total_cost) * 100 if total_cost > 0 else 0
        
        print("-" * 75)
        print(f"Total Portfolio Value: ${total_value:,.2f}")
        print(f"Total Cost Basis: ${total_cost:,.2f}")
        print(f"Total Gain/Loss: ${total_gain_loss:,.2f} ({total_gain_loss_pct:+.1f}%)")
        
        return portfolio
    
    def track_goals(self):
        """Track financial goals progress."""
        print(f"\n🎯 FINANCIAL GOALS")
        print("-" * 50)
        
        goals = self.goal_tracker.get_all_goals()
        
        if not goals:
            print("No financial goals set. Add goals using the --add-goal option.")
            return {}
        
        for goal_id, goal in goals.items():
            progress_pct = (goal['current_amount'] / goal['target_amount']) * 100
            remaining = goal['target_amount'] - goal['current_amount']
            
            # Calculate months remaining to target date
            target_date = datetime.strptime(goal['target_date'], '%Y-%m-%d')
            months_remaining = max(0, (target_date - datetime.now()).days / 30.44)
            monthly_needed = remaining / months_remaining if months_remaining > 0 else remaining
            
            status = "✅" if progress_pct >= 100 else "🟡" if progress_pct >= 75 else "🔴"
            
            print(f"\n{goal['name']} {status}")
            print(f"  Target: ${goal['target_amount']:,.2f} by {goal['target_date']}")
            print(f"  Current: ${goal['current_amount']:,.2f} ({progress_pct:.1f}%)")
            print(f"  Remaining: ${remaining:,.2f}")
            if months_remaining > 0:
                print(f"  Monthly needed: ${monthly_needed:,.2f}")
        
        return goals
    
    def generate_summary_report(self):
        """Generate and display comprehensive summary report."""
        print(f"\n📋 FINANCIAL SUMMARY REPORT")
        print("=" * 60)
        
        # Get data from all components
        cash_flow = self.analyze_cash_flow(6)
        categories = self.analyze_spending_categories()
        net_worth_history = self.track_net_worth()
        portfolio = self.track_investments()
        goals = self.track_goals()
        
        # Generate report file
        report_data = {
            'cash_flow': cash_flow,
            'categories': categories,
            'net_worth_history': net_worth_history,
            'portfolio': portfolio,
            'goals': goals
        }
        
        report_file = self.report_generator.generate_summary_report(report_data)
        print(f"\n📄 Detailed report saved to: {report_file}")
        
        return report_data
    
    def create_visualizations(self, report_data):
        """Create and save financial visualizations."""
        print(f"\n📊 GENERATING VISUALIZATIONS")
        print("-" * 50)
        
        try:
            # Create various charts
            charts = self.visualizer.create_all_charts(report_data)
            
            print("Generated charts:")
            for chart_name, chart_path in charts.items():
                print(f"  📈 {chart_name}: {chart_path}")
            
            return charts
        except Exception as e:
            print(f"❌ Error creating visualizations: {e}")
            return {}
    
    def run_dashboard(self, args):
        """Main dashboard execution."""
        self.display_banner()
        
        # Handle specific actions
        if args.import_csv:
            self.import_transactions(args.import_csv)
            return
        
        if args.add_investment:
            symbol, shares, cost_basis = args.add_investment
            self.investment_tracker.add_investment(symbol, float(shares), float(cost_basis))
            print(f"✅ Added {shares} shares of {symbol} at ${cost_basis}/share")
            return
        
        if args.add_goal:
            name, target_amount, target_date = args.add_goal
            self.goal_tracker.add_goal(name, float(target_amount), target_date)
            print(f"✅ Added goal '{name}' with target ${target_amount} by {target_date}")
            return
        
        if args.update_net_worth:
            assets, liabilities = args.update_net_worth
            self.net_worth_tracker.update_assets_liabilities(float(assets), float(liabilities))
            print(f"✅ Updated net worth: Assets=${assets}, Liabilities=${liabilities}")
            return
        
        # Run full dashboard analysis
        report_data = self.generate_summary_report()
        
        if args.create_charts:
            self.create_visualizations(report_data)
        
        print(f"\n🎉 Dashboard analysis complete!")
        print(f"📂 Check the '{self.reports_dir}' folder for detailed reports and charts.")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Personal Finance Dashboard - Comprehensive Financial Analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                                    # Run full dashboard
  python main.py --import-csv transactions.csv     # Import transactions
  python main.py --add-investment AAPL 10 150.00   # Add investment
  python main.py --add-goal "House" 50000 2025-12-31  # Add financial goal
  python main.py --update-net-worth 100000 25000   # Update assets/liabilities
  python main.py --create-charts                   # Include visualizations
        """
    )
    
    parser.add_argument('--import-csv', help='Import transactions from CSV file')
    parser.add_argument('--add-investment', nargs=3, metavar=('SYMBOL', 'SHARES', 'COST_BASIS'),
                       help='Add investment (symbol, shares, cost basis per share)')
    parser.add_argument('--add-goal', nargs=3, metavar=('NAME', 'TARGET_AMOUNT', 'TARGET_DATE'),
                       help='Add financial goal (name, target amount, target date YYYY-MM-DD)')
    parser.add_argument('--update-net-worth', nargs=2, metavar=('ASSETS', 'LIABILITIES'),
                       help='Update total assets and liabilities')
    parser.add_argument('--create-charts', action='store_true',
                       help='Generate visualization charts')
    
    args = parser.parse_args()
    
    try:
        dashboard = PersonalFinanceDashboard()
        dashboard.run_dashboard(args)
    except KeyboardInterrupt:
        print("\n\n👋 Dashboard interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error running dashboard: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()