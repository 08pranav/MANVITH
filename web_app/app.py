#!/usr/bin/env python3
"""
Flask Web Application for Personal Finance Dashboard
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_file
import os
import sys
import json
import pandas as pd
from datetime import datetime, timedelta
import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# Add parent directory to path to import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.transaction_processor import TransactionProcessor
from modules.net_worth_tracker import NetWorthTracker
from modules.investment_tracker import InvestmentTracker
from modules.goal_tracker import GoalTracker
from modules.report_generator import ReportGenerator
from modules.data_visualizer import DataVisualizer

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Configuration
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'reports')

# Initialize components
tp = TransactionProcessor(DATA_DIR)
nwt = NetWorthTracker(DATA_DIR)
it = InvestmentTracker(DATA_DIR)
gt = GoalTracker(DATA_DIR)
rg = ReportGenerator(REPORTS_DIR)
dv = DataVisualizer(REPORTS_DIR)

@app.route('/')
def dashboard():
    """Main dashboard page"""
    try:
        # Get financial summary
        transactions = tp._load_transactions()
        cash_flow = tp.get_monthly_cash_flow()
        net_worth = nwt.calculate_current_net_worth()
        portfolio_summary = it.get_portfolio_summary()
        portfolio_value = sum(data.get('current_value', 0) for data in portfolio_summary.values()) if portfolio_summary else 0
        goals = gt.get_all_goals()
        
        # Calculate key metrics
        total_transactions = len(transactions)
        current_month_flow = cash_flow.get(datetime.now().strftime('%Y-%m'), 0)
        active_goals = len([g for g in goals if g['status'] == 'active'])
        
        return render_template('dashboard.html', 
                             net_worth=net_worth,
                             portfolio_value=portfolio_value,
                             current_month_flow=current_month_flow,
                             total_transactions=total_transactions,
                             active_goals=active_goals,
                             cash_flow=cash_flow)
    except Exception as e:
        flash(f'Error loading dashboard: {str(e)}', 'error')
        return render_template('dashboard.html', 
                             net_worth=0,
                             portfolio_value=0,
                             current_month_flow=0,
                             total_transactions=0,
                             active_goals=0,
                             cash_flow={})

@app.route('/transactions')
def transactions():
    """Transactions page"""
    try:
        transactions = tp._load_transactions()
        categories = tp.get_spending_by_category()
        return render_template('transactions.html', 
                             transactions=transactions,
                             categories=categories)
    except Exception as e:
        flash(f'Error loading transactions: {str(e)}', 'error')
        return render_template('transactions.html', 
                             transactions=[],
                             categories={})

@app.route('/net_worth')
def net_worth():
    """Net Worth page"""
    try:
        current_net_worth = nwt.calculate_current_net_worth()
        assets = nwt.get_asset_breakdown()
        liabilities = nwt.get_liability_breakdown()
        history = nwt.get_net_worth_history()
        
        return render_template('net_worth.html',
                             current_net_worth=current_net_worth,
                             assets=assets,
                             liabilities=liabilities,
                             history=history)
    except Exception as e:
        flash(f'Error loading net worth: {str(e)}', 'error')
        return render_template('net_worth.html',
                             current_net_worth=0,
                             assets=[],
                             liabilities=[],
                             history={})

@app.route('/investments')
def investments():
    """Investments page"""
    try:
        portfolio = it.load_portfolio()
        portfolio_summary = it.get_portfolio_summary()
        portfolio_value = sum(data.get('current_value', 0) for data in portfolio_summary.values()) if portfolio_summary else 0
        performance = it.get_portfolio_performance()
        
        return render_template('investments.html',
                             portfolio=portfolio,
                             portfolio_value=portfolio_value,
                             performance=performance)
    except Exception as e:
        flash(f'Error loading investments: {str(e)}', 'error')
        return render_template('investments.html',
                             portfolio=[],
                             portfolio_value=0,
                             performance={})

@app.route('/goals')
def goals():
    """Goals page"""
    try:
        goals = gt.get_goals()
        return render_template('goals.html', goals=goals)
    except Exception as e:
        flash(f'Error loading goals: {str(e)}', 'error')
        return render_template('goals.html', goals=[])

@app.route('/reports')
def reports():
    """Reports page"""
    try:
        # Collect data for reports
        portfolio_summary = it.get_portfolio_summary()
        calc_portfolio_value = sum(data.get('current_value', 0) for data in portfolio_summary.values()) if portfolio_summary else 0
        
        data = {
            'transactions': tp._load_transactions(),
            'cash_flow': tp.get_monthly_cash_flow(),
            'categories': tp.get_spending_by_category(),
            'net_worth': nwt.calculate_current_net_worth(),
            'net_worth_history': nwt.get_net_worth_history(),
            'assets': nwt.get_asset_breakdown(),
            'liabilities': nwt.get_liability_breakdown(),
            'portfolio': it.load_portfolio(),
            'portfolio_value': calc_portfolio_value,
            'goals': gt.get_all_goals()
        }
        
        # Generate reports
        summary_file = rg.generate_summary_report(data)
        data_file = None  # We'll handle data export differently
        
        # List existing reports
        report_files = []
        if os.path.exists(REPORTS_DIR):
            for file in os.listdir(REPORTS_DIR):
                if file.endswith(('.md', '.json', '.csv')):
                    file_path = os.path.join(REPORTS_DIR, file)
                    file_size = os.path.getsize(file_path)
                    file_time = datetime.fromtimestamp(os.path.getmtime(file_path))
                    report_files.append({
                        'name': file,
                        'size': file_size,
                        'modified': file_time
                    })
        
        return render_template('reports.html',
                             summary_file=summary_file,
                             data_file=data_file,
                             report_files=report_files)
    except Exception as e:
        flash(f'Error loading reports: {str(e)}', 'error')
        return render_template('reports.html',
                             summary_file=None,
                             data_file=None,
                             report_files=[])

@app.route('/upload_transactions', methods=['POST'])
def upload_transactions():
    """Handle CSV transaction upload"""
    try:
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(url_for('transactions'))
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(url_for('transactions'))
        
        if file and file.filename.endswith('.csv'):
            # Save uploaded file temporarily
            temp_path = os.path.join(DATA_DIR, 'temp_upload.csv')
            file.save(temp_path)
            
            # Import transactions
            imported_transactions = tp.import_from_csv(temp_path)
            imported_count = len(imported_transactions)
            
            # Clean up temp file
            os.remove(temp_path)
            
            flash(f'Successfully imported {imported_count} transactions', 'success')
        else:
            flash('Please upload a CSV file', 'error')
    except Exception as e:
        flash(f'Error importing transactions: {str(e)}', 'error')
    
    return redirect(url_for('transactions'))

@app.route('/add_asset', methods=['POST'])
def add_asset():
    """Add a new asset"""
    try:
        data = request.get_json()
        category = data.get('category', 'Other')
        name = data['name']
        value = data['value']
        nwt.update_asset(category, name, value)
        return jsonify({'success': True, 'message': 'Asset added successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/add_liability', methods=['POST'])
def add_liability():
    """Add a new liability"""
    try:
        data = request.get_json()
        category = data.get('category', 'Other')
        value = data['value']
        nwt.update_liability(category, value)
        return jsonify({'success': True, 'message': 'Liability added successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/add_investment', methods=['POST'])
def add_investment():
    """Add a new investment"""
    try:
        data = request.get_json()
        it.add_investment(data['symbol'], data['shares'], data['purchase_price'])
        return jsonify({'success': True, 'message': 'Investment added successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/add_goal', methods=['POST'])
def add_goal():
    """Add a new financial goal"""
    try:
        data = request.get_json()
        gt.add_goal(data['name'], data['target_amount'], data['target_date'], 
                   data.get('current_amount', 0), data.get('category', 'General'))
        return jsonify({'success': True, 'message': 'Goal added successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/update_goal_progress', methods=['POST'])
def update_goal_progress():
    """Update goal progress"""
    try:
        data = request.get_json()
        gt.update_progress(data['goal_id'], data['amount'])
        return jsonify({'success': True, 'message': 'Goal progress updated'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/chart/<chart_type>')
def get_chart(chart_type):
    """Generate and return chart as base64 image"""
    try:
        plt.style.use('seaborn-v0_8')
        fig, ax = plt.subplots(figsize=(10, 6))
        
        if chart_type == 'cash_flow':
            cash_flow = tp.calculate_monthly_cash_flow()
            if cash_flow:
                months = list(cash_flow.keys())
                values = list(cash_flow.values())
                ax.plot(months, values, marker='o', linewidth=2, markersize=6)
                ax.set_title('Monthly Cash Flow', fontsize=16, fontweight='bold')
                ax.set_xlabel('Month')
                ax.set_ylabel('Amount ($)')
                ax.grid(True, alpha=0.3)
                plt.xticks(rotation=45)
        
        elif chart_type == 'categories':
            categories = tp.get_category_breakdown()
            if categories:
                cats = list(categories.keys())
                values = list(categories.values())
                colors = plt.cm.Set3(range(len(cats)))
                ax.pie(values, labels=cats, autopct='%1.1f%%', colors=colors)
                ax.set_title('Spending by Category', fontsize=16, fontweight='bold')
        
        elif chart_type == 'net_worth':
            history = nwt.get_net_worth_history()
            if history:
                dates = list(history.keys())
                values = list(history.values())
                ax.plot(dates, values, marker='o', linewidth=2, markersize=6, color='green')
                ax.set_title('Net Worth Over Time', fontsize=16, fontweight='bold')
                ax.set_xlabel('Date')
                ax.set_ylabel('Net Worth ($)')
                ax.grid(True, alpha=0.3)
                plt.xticks(rotation=45)
        
        elif chart_type == 'portfolio':
            portfolio = it.get_portfolio()
            if portfolio:
                symbols = [inv['symbol'] for inv in portfolio]
                values = [inv['shares'] * inv.get('current_price', inv['purchase_price']) for inv in portfolio]
                colors = plt.cm.Set2(range(len(symbols)))
                ax.pie(values, labels=symbols, autopct='%1.1f%%', colors=colors)
                ax.set_title('Portfolio Distribution', fontsize=16, fontweight='bold')
        
        else:
            ax.text(0.5, 0.5, 'Chart not available', ha='center', va='center', transform=ax.transAxes)
        
        plt.tight_layout()
        
        # Convert plot to base64 string
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
        img_buffer.seek(0)
        img_data = base64.b64encode(img_buffer.getvalue()).decode()
        plt.close()
        
        return jsonify({'image': f'data:image/png;base64,{img_data}'})
    
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/download_report/<filename>')
def download_report(filename):
    """Download report file"""
    try:
        file_path = os.path.join(REPORTS_DIR, filename)
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            flash('Report file not found', 'error')
            return redirect(url_for('reports'))
    except Exception as e:
        flash(f'Error downloading report: {str(e)}', 'error')
        return redirect(url_for('reports'))

if __name__ == '__main__':
    # Ensure directories exist
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)
    
    print("Starting Personal Finance Dashboard Web App...")
    print("Access the dashboard at: http://localhost:5001")
    app.run(debug=True, host='0.0.0.0', port=5001)