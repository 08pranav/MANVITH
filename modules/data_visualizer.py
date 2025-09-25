"""
Data Visualizer Module
Creates charts and graphs for financial data visualization.
"""

import os
from datetime import datetime
import json


class DataVisualizer:
    """Creates financial data visualizations using matplotlib."""
    
    def __init__(self, reports_dir):
        """Initialize with reports directory."""
        self.reports_dir = reports_dir
        os.makedirs(reports_dir, exist_ok=True)
        
        # Try to import matplotlib and related libraries
        try:
            import matplotlib
            matplotlib.use('Agg')  # Use non-interactive backend
            import matplotlib.pyplot as plt
            import matplotlib.dates as mdates
            from matplotlib.patches import Wedge
            import numpy as np
            
            self.plt = plt
            self.mdates = mdates
            self.np = np
            self.has_matplotlib = True
            
            # Set style
            plt.style.use('default')
            plt.rcParams['figure.figsize'] = (12, 8)
            plt.rcParams['font.size'] = 10
            plt.rcParams['axes.grid'] = True
            plt.rcParams['grid.alpha'] = 0.3
            
        except ImportError:
            self.has_matplotlib = False
            print("Warning: matplotlib not available. Charts will not be generated.")
            print("Install with: pip install matplotlib")
    
    def create_all_charts(self, data):
        """Create all available charts."""
        if not self.has_matplotlib:
            return {}
        
        charts = {}
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        try:
            # Cash flow chart
            if 'cash_flow' in data and data['cash_flow']:
                chart_path = self.create_cash_flow_chart(data['cash_flow'], timestamp)
                if chart_path:
                    charts['Cash Flow'] = chart_path
            
            # Spending categories pie chart
            if 'categories' in data and data['categories']:
                chart_path = self.create_spending_pie_chart(data['categories'], timestamp)
                if chart_path:
                    charts['Spending Categories'] = chart_path
            
            # Net worth trend chart
            if 'net_worth_history' in data and data['net_worth_history']:
                chart_path = self.create_net_worth_chart(data['net_worth_history'], timestamp)
                if chart_path:
                    charts['Net Worth Trend'] = chart_path
            
            # Portfolio performance chart
            if 'portfolio' in data and data['portfolio']:
                chart_path = self.create_portfolio_chart(data['portfolio'], timestamp)
                if chart_path:
                    charts['Portfolio Performance'] = chart_path
            
            # Goals progress chart
            if 'goals' in data and data['goals']:
                chart_path = self.create_goals_chart(data['goals'], timestamp)
                if chart_path:
                    charts['Goals Progress'] = chart_path
            
            # Create dashboard overview
            overview_path = self.create_dashboard_overview(data, timestamp)
            if overview_path:
                charts['Dashboard Overview'] = overview_path
            
        except Exception as e:
            print(f"Error creating charts: {e}")
        
        return charts
    
    def create_cash_flow_chart(self, cash_flow_data, timestamp):
        """Create cash flow bar chart."""
        if not self.has_matplotlib or not cash_flow_data:
            return None
        
        try:
            fig, ax = self.plt.subplots(figsize=(12, 6))
            
            months = list(cash_flow_data.keys())
            income = [data['income'] for data in cash_flow_data.values()]
            expenses = [data['expenses'] for data in cash_flow_data.values()]
            net_flow = [inc - exp for inc, exp in zip(income, expenses)]
            
            x = range(len(months))
            width = 0.25
            
            # Create bars
            bars1 = ax.bar([i - width for i in x], income, width, label='Income', color='#2E8B57', alpha=0.8)
            bars2 = ax.bar(x, expenses, width, label='Expenses', color='#DC143C', alpha=0.8)
            bars3 = ax.bar([i + width for i in x], net_flow, width, label='Net Flow', color='#4169E1', alpha=0.8)
            
            # Customize chart
            ax.set_xlabel('Month')
            ax.set_ylabel('Amount ($)')
            ax.set_title('Monthly Cash Flow Analysis', fontsize=14, fontweight='bold')
            ax.set_xticks(x)
            ax.set_xticklabels(months, rotation=45)
            ax.legend()
            
            # Add value labels on bars
            for bars in [bars1, bars2, bars3]:
                for bar in bars:
                    height = bar.get_height()
                    if height != 0:
                        ax.annotate(f'${height:,.0f}',
                                  xy=(bar.get_x() + bar.get_width() / 2, height),
                                  xytext=(0, 3 if height > 0 else -15),
                                  textcoords="offset points",
                                  ha='center', va='bottom' if height > 0 else 'top',
                                  fontsize=8)
            
            # Format y-axis as currency
            ax.yaxis.set_major_formatter(self.plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
            
            self.plt.tight_layout()
            
            chart_path = os.path.join(self.reports_dir, f'cash_flow_chart_{timestamp}.png')
            self.plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            self.plt.close()
            
            return chart_path
            
        except Exception as e:
            print(f"Error creating cash flow chart: {e}")
            return None
    
    def create_spending_pie_chart(self, categories_data, timestamp):
        """Create spending categories pie chart."""
        if not self.has_matplotlib or not categories_data:
            return None
        
        try:
            fig, ax = self.plt.subplots(figsize=(10, 8))
            
            # Prepare data
            categories = list(categories_data.keys())
            amounts = list(categories_data.values())
            total = sum(amounts)
            
            # Color scheme
            colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', 
                     '#DDA0DD', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E9']
            
            # Create pie chart
            wedges, texts, autotexts = ax.pie(amounts, labels=categories, autopct='%1.1f%%',
                                            startangle=90, colors=colors[:len(categories)])
            
            # Customize text
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
            
            ax.set_title('Spending by Category', fontsize=14, fontweight='bold')
            
            # Add total spending
            ax.text(0, -1.3, f'Total Spending: ${total:,.2f}', 
                   ha='center', fontsize=12, fontweight='bold')
            
            self.plt.tight_layout()
            
            chart_path = os.path.join(self.reports_dir, f'spending_categories_{timestamp}.png')
            self.plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            self.plt.close()
            
            return chart_path
            
        except Exception as e:
            print(f"Error creating spending pie chart: {e}")
            return None
    
    def create_net_worth_chart(self, net_worth_history, timestamp):
        """Create net worth trend line chart."""
        if not self.has_matplotlib or not net_worth_history:
            return None
        
        try:
            fig, ax = self.plt.subplots(figsize=(12, 6))
            
            # Prepare data
            dates = [datetime.strptime(record['date'], '%Y-%m-%d') for record in net_worth_history]
            net_worths = [record['net_worth'] for record in net_worth_history]
            assets = [record['assets'] for record in net_worth_history]
            liabilities = [record['liabilities'] for record in net_worth_history]
            
            # Create lines
            ax.plot(dates, net_worths, marker='o', linewidth=2, markersize=4, 
                   label='Net Worth', color='#2E8B57')
            ax.plot(dates, assets, marker='s', linewidth=1, markersize=3, 
                   label='Assets', color='#4169E1', alpha=0.7)
            ax.plot(dates, liabilities, marker='^', linewidth=1, markersize=3, 
                   label='Liabilities', color='#DC143C', alpha=0.7)
            
            # Customize chart
            ax.set_xlabel('Date')
            ax.set_ylabel('Amount ($)')
            ax.set_title('Net Worth Trend Over Time', fontsize=14, fontweight='bold')
            ax.legend()
            
            # Format x-axis
            ax.xaxis.set_major_formatter(self.mdates.DateFormatter('%Y-%m-%d'))
            ax.xaxis.set_major_locator(self.mdates.MonthLocator(interval=1))
            self.plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
            
            # Format y-axis as currency
            ax.yaxis.set_major_formatter(self.plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
            
            # Add horizontal line at zero
            ax.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
            
            self.plt.tight_layout()
            
            chart_path = os.path.join(self.reports_dir, f'net_worth_trend_{timestamp}.png')
            self.plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            self.plt.close()
            
            return chart_path
            
        except Exception as e:
            print(f"Error creating net worth chart: {e}")
            return None
    
    def create_portfolio_chart(self, portfolio_data, timestamp):
        """Create portfolio performance chart."""
        if not self.has_matplotlib or not portfolio_data:
            return None
        
        try:
            fig, (ax1, ax2) = self.plt.subplots(1, 2, figsize=(15, 6))
            
            # Prepare data
            symbols = list(portfolio_data.keys())
            current_values = []
            gain_losses = []
            gain_loss_pcts = []
            
            for symbol, data in portfolio_data.items():
                current_price = data.get('current_price', 0)
                current_value = data['shares'] * current_price
                cost_value = data['shares'] * data['cost_basis']
                gain_loss = current_value - cost_value
                gain_loss_pct = (gain_loss / cost_value) * 100 if cost_value > 0 else 0
                
                current_values.append(current_value)
                gain_losses.append(gain_loss)
                gain_loss_pcts.append(gain_loss_pct)
            
            # Chart 1: Portfolio allocation pie chart
            colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', 
                     '#DDA0DD', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E9']
            
            wedges, texts, autotexts = ax1.pie(current_values, labels=symbols, autopct='%1.1f%%',
                                             startangle=90, colors=colors[:len(symbols)])
            
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
            
            ax1.set_title('Portfolio Allocation', fontweight='bold')
            
            # Chart 2: Gain/Loss bar chart
            colors_gl = ['#2E8B57' if x >= 0 else '#DC143C' for x in gain_loss_pcts]
            bars = ax2.bar(symbols, gain_loss_pcts, color=colors_gl, alpha=0.8)
            
            ax2.set_xlabel('Symbol')
            ax2.set_ylabel('Gain/Loss (%)')
            ax2.set_title('Investment Performance', fontweight='bold')
            ax2.axhline(y=0, color='gray', linestyle='-', alpha=0.5)
            
            # Add value labels on bars
            for bar, pct in zip(bars, gain_loss_pcts):
                height = bar.get_height()
                ax2.annotate(f'{pct:+.1f}%',
                           xy=(bar.get_x() + bar.get_width() / 2, height),
                           xytext=(0, 3 if height >= 0 else -15),
                           textcoords="offset points",
                           ha='center', va='bottom' if height >= 0 else 'top',
                           fontweight='bold')
            
            self.plt.tight_layout()
            
            chart_path = os.path.join(self.reports_dir, f'portfolio_performance_{timestamp}.png')
            self.plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            self.plt.close()
            
            return chart_path
            
        except Exception as e:
            print(f"Error creating portfolio chart: {e}")
            return None
    
    def create_goals_chart(self, goals_data, timestamp):
        """Create financial goals progress chart."""
        if not self.has_matplotlib or not goals_data:
            return None
        
        try:
            active_goals = {k: v for k, v in goals_data.items() if v['status'] == 'active'}
            
            if not active_goals:
                return None
            
            fig, ax = self.plt.subplots(figsize=(12, 6))
            
            # Prepare data
            goal_names = [goal['name'] for goal in active_goals.values()]
            progress_pcts = [goal['progress_percent'] for goal in active_goals.values()]
            target_amounts = [goal['target_amount'] for goal in active_goals.values()]
            
            # Create horizontal bar chart
            colors = ['#2E8B57' if pct >= 100 else '#4169E1' if pct >= 75 else '#FFA500' if pct >= 50 else '#DC143C' 
                     for pct in progress_pcts]
            
            bars = ax.barh(goal_names, progress_pcts, color=colors, alpha=0.8)
            
            # Add target line at 100%
            ax.axvline(x=100, color='gray', linestyle='--', alpha=0.7, label='Target')
            
            # Customize chart
            ax.set_xlabel('Progress (%)')
            ax.set_title('Financial Goals Progress', fontsize=14, fontweight='bold')
            ax.set_xlim(0, max(110, max(progress_pcts) * 1.1))
            
            # Add progress labels
            for i, (bar, pct, target) in enumerate(zip(bars, progress_pcts, target_amounts)):
                width = bar.get_width()
                ax.annotate(f'{pct:.1f}%',
                           xy=(width, bar.get_y() + bar.get_height() / 2),
                           xytext=(5, 0),
                           textcoords="offset points",
                           ha='left', va='center',
                           fontweight='bold')
                
                # Add target amount on the right
                ax.text(ax.get_xlim()[1] * 0.98, bar.get_y() + bar.get_height() / 2,
                       f'${target:,.0f}',
                       ha='right', va='center', fontsize=9, alpha=0.7)
            
            self.plt.tight_layout()
            
            chart_path = os.path.join(self.reports_dir, f'goals_progress_{timestamp}.png')
            self.plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            self.plt.close()
            
            return chart_path
            
        except Exception as e:
            print(f"Error creating goals chart: {e}")
            return None
    
    def create_dashboard_overview(self, data, timestamp):
        """Create comprehensive dashboard overview."""
        if not self.has_matplotlib:
            return None
        
        try:
            fig = self.plt.figure(figsize=(16, 12))
            
            # Create grid layout
            gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
            
            # 1. Net worth trend (top left)
            if 'net_worth_history' in data and data['net_worth_history']:
                ax1 = fig.add_subplot(gs[0, 0])
                history = data['net_worth_history']
                dates = [datetime.strptime(record['date'], '%Y-%m-%d') for record in history]
                net_worths = [record['net_worth'] for record in history]
                
                ax1.plot(dates, net_worths, marker='o', linewidth=2, color='#2E8B57')
                ax1.set_title('Net Worth Trend', fontweight='bold')
                ax1.tick_params(axis='x', rotation=45, labelsize=8)
                ax1.yaxis.set_major_formatter(self.plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
            
            # 2. Cash flow (top middle)
            if 'cash_flow' in data and data['cash_flow']:
                ax2 = fig.add_subplot(gs[0, 1])
                cash_flow = data['cash_flow']
                months = list(cash_flow.keys())[-6:]  # Last 6 months
                net_flows = [cash_flow[month]['income'] - cash_flow[month]['expenses'] for month in months]
                
                colors = ['#2E8B57' if x >= 0 else '#DC143C' for x in net_flows]
                ax2.bar(months, net_flows, color=colors, alpha=0.8)
                ax2.set_title('Monthly Net Flow', fontweight='bold')
                ax2.tick_params(axis='x', rotation=45, labelsize=8)
                ax2.yaxis.set_major_formatter(self.plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
                ax2.axhline(y=0, color='gray', linestyle='-', alpha=0.5)
            
            # 3. Top spending categories (top right)
            if 'categories' in data and data['categories']:
                ax3 = fig.add_subplot(gs[0, 2])
                categories = data['categories']
                top_categories = sorted(categories.items(), key=lambda x: x[1], reverse=True)[:5]
                
                names, amounts = zip(*top_categories)
                ax3.barh(names, amounts, color='#DC143C', alpha=0.8)
                ax3.set_title('Top Spending Categories', fontweight='bold')
                ax3.tick_params(axis='y', labelsize=8)
                ax3.xaxis.set_major_formatter(self.plt.FuncFormatter(lambda x, p: f'${x/1000:.1f}K'))
            
            # 4. Portfolio allocation (middle left)
            if 'portfolio' in data and data['portfolio']:
                ax4 = fig.add_subplot(gs[1, 0])
                portfolio = data['portfolio']
                symbols = list(portfolio.keys())
                values = [data['shares'] * data.get('current_price', 0) for data in portfolio.values()]
                
                colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'][:len(symbols)]
                ax4.pie(values, labels=symbols, autopct='%1.1f%%', colors=colors)
                ax4.set_title('Portfolio Allocation', fontweight='bold')
            
            # 5. Goals progress (middle center)
            if 'goals' in data and data['goals']:
                ax5 = fig.add_subplot(gs[1, 1])
                goals = data['goals']
                active_goals = {k: v for k, v in goals.items() if v['status'] == 'active'}
                
                if active_goals:
                    names = [goal['name'][:15] + '...' if len(goal['name']) > 15 else goal['name'] 
                            for goal in active_goals.values()]
                    progress = [goal['progress_percent'] for goal in active_goals.values()]
                    
                    colors = ['#2E8B57' if p >= 100 else '#4169E1' if p >= 75 else '#FFA500' if p >= 50 else '#DC143C' 
                             for p in progress]
                    
                    ax5.barh(names, progress, color=colors, alpha=0.8)
                    ax5.set_title('Goals Progress', fontweight='bold')
                    ax5.set_xlim(0, 100)
                    ax5.axvline(x=100, color='gray', linestyle='--', alpha=0.5)
                    ax5.tick_params(axis='y', labelsize=8)
            
            # 6. Monthly income vs expenses (middle right)
            if 'cash_flow' in data and data['cash_flow']:
                ax6 = fig.add_subplot(gs[1, 2])
                cash_flow = data['cash_flow']
                months = list(cash_flow.keys())[-6:]
                income = [cash_flow[month]['income'] for month in months]
                expenses = [cash_flow[month]['expenses'] for month in months]
                
                x = range(len(months))
                width = 0.35
                
                ax6.bar([i - width/2 for i in x], income, width, label='Income', color='#2E8B57', alpha=0.8)
                ax6.bar([i + width/2 for i in x], expenses, width, label='Expenses', color='#DC143C', alpha=0.8)
                
                ax6.set_title('Income vs Expenses', fontweight='bold')
                ax6.set_xticks(x)
                ax6.set_xticklabels(months, rotation=45, fontsize=8)
                ax6.legend(fontsize=8)
                ax6.yaxis.set_major_formatter(self.plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
            
            # Add summary statistics (bottom row)
            ax7 = fig.add_subplot(gs[2, :])
            ax7.axis('off')
            
            # Calculate key metrics
            summary_text = self._get_summary_stats(data)
            ax7.text(0.5, 0.5, summary_text, transform=ax7.transAxes, fontsize=12,
                    ha='center', va='center', bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.5))
            
            fig.suptitle('Personal Finance Dashboard Overview', fontsize=16, fontweight='bold')
            
            chart_path = os.path.join(self.reports_dir, f'dashboard_overview_{timestamp}.png')
            self.plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            self.plt.close()
            
            return chart_path
            
        except Exception as e:
            print(f"Error creating dashboard overview: {e}")
            return None
    
    def _get_summary_stats(self, data):
        """Get summary statistics text."""
        stats = []
        
        # Net worth
        if 'net_worth_history' in data and data['net_worth_history']:
            current_nw = data['net_worth_history'][-1]['net_worth']
            stats.append(f"Net Worth: ${current_nw:,.0f}")
        
        # Monthly cash flow
        if 'cash_flow' in data and data['cash_flow']:
            total_income = sum(month_data['income'] for month_data in data['cash_flow'].values())
            total_expenses = sum(month_data['expenses'] for month_data in data['cash_flow'].values())
            avg_monthly_net = (total_income - total_expenses) / len(data['cash_flow'])
            stats.append(f"Avg Monthly Net: ${avg_monthly_net:,.0f}")
        
        # Portfolio value
        if 'portfolio' in data and data['portfolio']:
            portfolio_value = sum(
                investment['shares'] * investment.get('current_price', 0)
                for investment in data['portfolio'].values()
            )
            stats.append(f"Portfolio Value: ${portfolio_value:,.0f}")
        
        # Goals completion
        if 'goals' in data and data['goals']:
            active_goals = [g for g in data['goals'].values() if g['status'] == 'active']
            completed_goals = [g for g in data['goals'].values() if g['status'] == 'completed']
            stats.append(f"Goals: {len(completed_goals)}/{len(completed_goals) + len(active_goals)} Completed")
        
        return " | ".join(stats) if stats else "Financial Dashboard Summary"