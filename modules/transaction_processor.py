"""
Transaction Processor Module
Handles CSV import, transaction categorization, and cash flow analysis.
"""

import csv
import os
from datetime import datetime, timedelta
from collections import defaultdict
import json


class TransactionProcessor:
    """Processes financial transactions from CSV files."""
    
    def __init__(self, data_dir):
        """Initialize with data directory."""
        self.data_dir = data_dir
        self.transactions_file = os.path.join(data_dir, 'transactions.json')
        self.categories_file = os.path.join(data_dir, 'categories.json')
        
        # Default category mappings (can be customized)
        self.default_categories = {
            # Income
            'salary': 'Income',
            'wage': 'Income',
            'bonus': 'Income',
            'interest': 'Income',
            'dividend': 'Income',
            'refund': 'Income',
            
            # Housing
            'rent': 'Housing',
            'mortgage': 'Housing',
            'utilities': 'Housing',
            'insurance': 'Housing',
            'property tax': 'Housing',
            'maintenance': 'Housing',
            
            # Transportation
            'gas': 'Transportation',
            'fuel': 'Transportation',
            'car payment': 'Transportation',
            'auto insurance': 'Transportation',
            'uber': 'Transportation',
            'lyft': 'Transportation',
            'public transport': 'Transportation',
            
            # Food
            'grocery': 'Food',
            'restaurant': 'Food',
            'fast food': 'Food',
            'coffee': 'Food',
            'delivery': 'Food',
            
            # Entertainment
            'movie': 'Entertainment',
            'streaming': 'Entertainment',
            'game': 'Entertainment',
            'concert': 'Entertainment',
            'subscription': 'Entertainment',
            
            # Healthcare
            'doctor': 'Healthcare',
            'pharmacy': 'Healthcare',
            'dental': 'Healthcare',
            'health insurance': 'Healthcare',
            
            # Shopping
            'amazon': 'Shopping',
            'target': 'Shopping',
            'walmart': 'Shopping',
            'clothing': 'Shopping',
            
            # Bills
            'phone': 'Bills',
            'internet': 'Bills',
            'credit card': 'Bills',
            'loan': 'Bills',
        }
        
        self.load_categories()
    
    def load_categories(self):
        """Load custom category mappings."""
        if os.path.exists(self.categories_file):
            try:
                with open(self.categories_file, 'r') as f:
                    custom_categories = json.load(f)
                    self.default_categories.update(custom_categories)
            except Exception as e:
                print(f"Warning: Could not load custom categories: {e}")
    
    def save_categories(self):
        """Save category mappings to file."""
        try:
            with open(self.categories_file, 'w') as f:
                json.dump(self.default_categories, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save categories: {e}")
    
    def categorize_transaction(self, description, amount):
        """Categorize a transaction based on description and amount."""
        description_lower = description.lower()
        
        # Check for keywords in description
        for keyword, category in self.default_categories.items():
            if keyword in description_lower:
                return category
        
        # Default categorization based on amount
        if amount > 0:
            return 'Income'
        else:
            return 'Other Expenses'
    
    def import_from_csv(self, csv_file):
        """Import transactions from CSV file."""
        if not os.path.exists(csv_file):
            raise FileNotFoundError(f"CSV file not found: {csv_file}")
        
        transactions = []
        
        try:
            with open(csv_file, 'r', newline='', encoding='utf-8') as f:
                # Try to detect CSV format
                sample = f.read(1024)
                f.seek(0)
                
                # Common CSV formats
                dialect = csv.Sniffer().sniff(sample)
                reader = csv.DictReader(f, dialect=dialect)
                
                for row in reader:
                    # Try to map common column names
                    transaction = self._parse_csv_row(row)
                    if transaction:
                        transactions.append(transaction)
        
        except Exception as e:
            raise Exception(f"Error reading CSV file: {e}")
        
        # Save transactions
        self._save_transactions(transactions)
        
        return transactions
    
    def _parse_csv_row(self, row):
        """Parse a CSV row into a transaction."""
        # Common column name variations
        date_cols = ['date', 'Date', 'Transaction Date', 'trans_date']
        desc_cols = ['description', 'Description', 'Memo', 'Details', 'desc']
        amount_cols = ['amount', 'Amount', 'Transaction Amount', 'debit', 'credit']
        
        transaction = {}
        
        # Find date
        for col in date_cols:
            if col in row and row[col]:
                try:
                    # Try different date formats
                    date_str = row[col].strip()
                    for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%Y-%m-%d %H:%M:%S']:
                        try:
                            transaction['date'] = datetime.strptime(date_str, fmt).strftime('%Y-%m-%d')
                            break
                        except ValueError:
                            continue
                    break
                except:
                    continue
        
        # Find description
        for col in desc_cols:
            if col in row and row[col]:
                transaction['description'] = row[col].strip()
                break
        
        # Find amount
        for col in amount_cols:
            if col in row and row[col]:
                try:
                    amount_str = row[col].strip().replace('$', '').replace(',', '')
                    transaction['amount'] = float(amount_str)
                    break
                except ValueError:
                    continue
        
        # Handle separate debit/credit columns
        if 'amount' not in transaction:
            debit_val = 0
            credit_val = 0
            
            if 'debit' in row and row['debit']:
                try:
                    debit_val = float(row['debit'].replace('$', '').replace(',', ''))
                except ValueError:
                    pass
            
            if 'credit' in row and row['credit']:
                try:
                    credit_val = float(row['credit'].replace('$', '').replace(',', ''))
                except ValueError:
                    pass
            
            transaction['amount'] = credit_val - debit_val
        
        # Validate required fields
        if all(key in transaction for key in ['date', 'description', 'amount']):
            # Add category
            transaction['category'] = self.categorize_transaction(
                transaction['description'], 
                transaction['amount']
            )
            return transaction
        
        return None
    
    def _save_transactions(self, transactions):
        """Save transactions to JSON file."""
        existing_transactions = self._load_transactions()
        
        # Merge with existing transactions (avoid duplicates)
        existing_keys = set(
            (t['date'], t['description'], t['amount']) 
            for t in existing_transactions
        )
        
        new_transactions = [
            t for t in transactions 
            if (t['date'], t['description'], t['amount']) not in existing_keys
        ]
        
        all_transactions = existing_transactions + new_transactions
        
        # Sort by date
        all_transactions.sort(key=lambda x: x['date'])
        
        try:
            with open(self.transactions_file, 'w') as f:
                json.dump(all_transactions, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save transactions: {e}")
    
    def _load_transactions(self):
        """Load transactions from JSON file."""
        if os.path.exists(self.transactions_file):
            try:
                with open(self.transactions_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load transactions: {e}")
        return []
    
    def get_monthly_cash_flow(self, months=6):
        """Get monthly cash flow analysis."""
        transactions = self._load_transactions()
        
        # Calculate date range
        end_date = datetime.now()
        start_date = end_date - timedelta(days=months * 30)
        
        monthly_data = defaultdict(lambda: {'income': 0, 'expenses': 0})
        
        for transaction in transactions:
            trans_date = datetime.strptime(transaction['date'], '%Y-%m-%d')
            
            if start_date <= trans_date <= end_date:
                month_key = trans_date.strftime('%Y-%m')
                amount = transaction['amount']
                
                if amount > 0:
                    monthly_data[month_key]['income'] += amount
                else:
                    monthly_data[month_key]['expenses'] += abs(amount)
        
        return dict(monthly_data)
    
    def get_spending_by_category(self, months=6):
        """Get spending breakdown by category."""
        transactions = self._load_transactions()
        
        # Calculate date range
        end_date = datetime.now()
        start_date = end_date - timedelta(days=months * 30)
        
        category_spending = defaultdict(float)
        
        for transaction in transactions:
            trans_date = datetime.strptime(transaction['date'], '%Y-%m-%d')
            
            if start_date <= trans_date <= end_date and transaction['amount'] < 0:
                category = transaction['category']
                category_spending[category] += abs(transaction['amount'])
        
        return dict(category_spending)
    
    def get_recent_transactions(self, count=10):
        """Get most recent transactions."""
        transactions = self._load_transactions()
        return sorted(transactions, key=lambda x: x['date'], reverse=True)[:count]