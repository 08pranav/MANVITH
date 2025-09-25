"""
Net Worth Tracker Module
Tracks assets, liabilities, and net worth over time.
"""

import json
import os
from datetime import datetime
from collections import defaultdict


class NetWorthTracker:
    """Tracks net worth over time by managing assets and liabilities."""
    
    def __init__(self, data_dir):
        """Initialize with data directory."""
        self.data_dir = data_dir
        self.net_worth_file = os.path.join(data_dir, 'net_worth_history.json')
        self.assets_file = os.path.join(data_dir, 'assets.json')
        self.liabilities_file = os.path.join(data_dir, 'liabilities.json')
        
        # Initialize default data structure
        self.default_assets = {
            'cash_accounts': {
                'checking': 0.0,
                'savings': 0.0,
                'money_market': 0.0
            },
            'investment_accounts': {
                'brokerage': 0.0,
                'retirement_401k': 0.0,
                'ira': 0.0,
                'roth_ira': 0.0
            },
            'real_estate': {
                'primary_residence': 0.0,
                'rental_properties': 0.0
            },
            'other_assets': {
                'vehicles': 0.0,
                'personal_property': 0.0,
                'collectibles': 0.0
            }
        }
        
        self.default_liabilities = {
            'credit_cards': 0.0,
            'student_loans': 0.0,
            'mortgage': 0.0,
            'auto_loans': 0.0,
            'personal_loans': 0.0,
            'other_debts': 0.0
        }
    
    def load_assets(self):
        """Load assets from file."""
        if os.path.exists(self.assets_file):
            try:
                with open(self.assets_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load assets: {e}")
        
        # Create default assets file
        self.save_assets(self.default_assets)
        return self.default_assets.copy()
    
    def save_assets(self, assets):
        """Save assets to file."""
        try:
            with open(self.assets_file, 'w') as f:
                json.dump(assets, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save assets: {e}")
    
    def load_liabilities(self):
        """Load liabilities from file."""
        if os.path.exists(self.liabilities_file):
            try:
                with open(self.liabilities_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load liabilities: {e}")
        
        # Create default liabilities file
        self.save_liabilities(self.default_liabilities)
        return self.default_liabilities.copy()
    
    def save_liabilities(self, liabilities):
        """Save liabilities to file."""
        try:
            with open(self.liabilities_file, 'w') as f:
                json.dump(liabilities, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save liabilities: {e}")
    
    def calculate_total_assets(self):
        """Calculate total assets value."""
        assets = self.load_assets()
        total = 0.0
        
        def sum_nested_dict(d):
            total = 0.0
            for value in d.values():
                if isinstance(value, dict):
                    total += sum_nested_dict(value)
                else:
                    total += float(value)
            return total
        
        return sum_nested_dict(assets)
    
    def calculate_total_liabilities(self):
        """Calculate total liabilities value."""
        liabilities = self.load_liabilities()
        return sum(float(value) for value in liabilities.values())
    
    def calculate_current_net_worth(self):
        """Calculate current net worth."""
        total_assets = self.calculate_total_assets()
        total_liabilities = self.calculate_total_liabilities()
        return total_assets - total_liabilities
    
    def record_net_worth(self, net_worth=None):
        """Record net worth for current date."""
        if net_worth is None:
            net_worth = self.calculate_current_net_worth()
        
        today = datetime.now().strftime('%Y-%m-%d')
        
        history = self.load_net_worth_history()
        
        # Update if entry exists for today, otherwise add new entry
        entry_updated = False
        for entry in history:
            if entry['date'] == today:
                entry['net_worth'] = net_worth
                entry_updated = True
                break
        
        if not entry_updated:
            history.append({
                'date': today,
                'net_worth': net_worth,
                'assets': self.calculate_total_assets(),
                'liabilities': self.calculate_total_liabilities()
            })
        
        # Sort by date
        history.sort(key=lambda x: x['date'])
        
        self.save_net_worth_history(history)
        return net_worth
    
    def load_net_worth_history(self):
        """Load net worth history from file."""
        if os.path.exists(self.net_worth_file):
            try:
                with open(self.net_worth_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load net worth history: {e}")
        return []
    
    def save_net_worth_history(self, history):
        """Save net worth history to file."""
        try:
            with open(self.net_worth_file, 'w') as f:
                json.dump(history, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save net worth history: {e}")
    
    def get_net_worth_history(self):
        """Get net worth history."""
        return self.load_net_worth_history()
    
    def update_asset(self, category, subcategory, value):
        """Update specific asset value."""
        assets = self.load_assets()
        
        if category in assets:
            if subcategory and isinstance(assets[category], dict):
                assets[category][subcategory] = float(value)
            else:
                assets[category] = float(value)
            
            self.save_assets(assets)
            return True
        return False
    
    def update_liability(self, category, value):
        """Update specific liability value."""
        liabilities = self.load_liabilities()
        
        if category in liabilities:
            liabilities[category] = float(value)
            self.save_liabilities(liabilities)
            return True
        return False
    
    def update_assets_liabilities(self, total_assets, total_liabilities):
        """Update total assets and liabilities (simplified version)."""
        # Load current data
        assets = self.load_assets()
        liabilities = self.load_liabilities()
        
        # Calculate current totals
        current_assets = self.calculate_total_assets()
        current_liabilities = self.calculate_total_liabilities()
        
        # If current data exists, scale proportionally
        if current_assets > 0:
            scale_factor = total_assets / current_assets
            self._scale_nested_dict(assets, scale_factor)
        else:
            # Put all in checking account if no current data
            assets['cash_accounts']['checking'] = total_assets
        
        if current_liabilities > 0:
            scale_factor = total_liabilities / current_liabilities
            for key in liabilities:
                liabilities[key] *= scale_factor
        else:
            # Put all in credit cards if no current data
            liabilities['credit_cards'] = total_liabilities
        
        # Save updated data
        self.save_assets(assets)
        self.save_liabilities(liabilities)
    
    def _scale_nested_dict(self, d, scale_factor):
        """Scale all numeric values in a nested dictionary."""
        for key, value in d.items():
            if isinstance(value, dict):
                self._scale_nested_dict(value, scale_factor)
            else:
                d[key] = float(value) * scale_factor
    
    def get_asset_breakdown(self):
        """Get detailed asset breakdown."""
        assets = self.load_assets()
        breakdown = {}
        
        def flatten_dict(d, parent_key=''):
            items = []
            for key, value in d.items():
                new_key = f"{parent_key}_{key}" if parent_key else key
                if isinstance(value, dict):
                    items.extend(flatten_dict(value, new_key).items())
                else:
                    items.append((new_key.replace('_', ' ').title(), float(value)))
            return dict(items)
        
        return flatten_dict(assets)
    
    def get_liability_breakdown(self):
        """Get detailed liability breakdown."""
        liabilities = self.load_liabilities()
        return {key.replace('_', ' ').title(): float(value) 
                for key, value in liabilities.items()}
    
    def get_net_worth_trend(self, months=12):
        """Get net worth trend over specified months."""
        history = self.get_net_worth_history()
        
        if len(history) < 2:
            return None
        
        # Get data for the specified period
        end_date = datetime.now()
        start_date = end_date.replace(month=end_date.month - months)
        
        filtered_history = [
            entry for entry in history
            if start_date <= datetime.strptime(entry['date'], '%Y-%m-%d') <= end_date
        ]
        
        if len(filtered_history) < 2:
            return None
        
        # Calculate trend
        first_value = filtered_history[0]['net_worth']
        last_value = filtered_history[-1]['net_worth']
        change = last_value - first_value
        change_percent = (change / first_value) * 100 if first_value != 0 else 0
        
        return {
            'start_value': first_value,
            'end_value': last_value,
            'change': change,
            'change_percent': change_percent,
            'data_points': len(filtered_history)
        }