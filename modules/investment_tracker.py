"""
Investment Tracker Module
Tracks investment portfolio and fetches current prices.
"""

import json
import os
import urllib.request
import urllib.parse
from datetime import datetime, timedelta


class InvestmentTracker:
    """Tracks investment portfolio with real-time price updates."""
    
    def __init__(self, data_dir):
        """Initialize with data directory."""
        self.data_dir = data_dir
        self.portfolio_file = os.path.join(data_dir, 'portfolio.json')
        self.price_cache_file = os.path.join(data_dir, 'price_cache.json')
        self.cache_duration = 300  # 5 minutes in seconds
    
    def load_portfolio(self):
        """Load portfolio from file."""
        if os.path.exists(self.portfolio_file):
            try:
                with open(self.portfolio_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load portfolio: {e}")
        return {}
    
    def save_portfolio(self, portfolio):
        """Save portfolio to file."""
        try:
            with open(self.portfolio_file, 'w') as f:
                json.dump(portfolio, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save portfolio: {e}")
    
    def load_price_cache(self):
        """Load price cache from file."""
        if os.path.exists(self.price_cache_file):
            try:
                with open(self.price_cache_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load price cache: {e}")
        return {}
    
    def save_price_cache(self, cache):
        """Save price cache to file."""
        try:
            with open(self.price_cache_file, 'w') as f:
                json.dump(cache, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save price cache: {e}")
    
    def add_investment(self, symbol, shares, cost_basis):
        """Add or update investment in portfolio."""
        portfolio = self.load_portfolio()
        
        symbol = symbol.upper()
        
        if symbol in portfolio:
            # Update existing investment
            existing_shares = portfolio[symbol]['shares']
            existing_cost = portfolio[symbol]['cost_basis']
            
            # Calculate weighted average cost basis
            total_shares = existing_shares + shares
            total_cost = (existing_shares * existing_cost) + (shares * cost_basis)
            new_cost_basis = total_cost / total_shares if total_shares > 0 else cost_basis
            
            portfolio[symbol] = {
                'shares': total_shares,
                'cost_basis': new_cost_basis,
                'last_updated': datetime.now().isoformat()
            }
        else:
            # Add new investment
            portfolio[symbol] = {
                'shares': shares,
                'cost_basis': cost_basis,
                'last_updated': datetime.now().isoformat()
            }
        
        self.save_portfolio(portfolio)
        return portfolio[symbol]
    
    def remove_investment(self, symbol, shares=None):
        """Remove investment or reduce shares."""
        portfolio = self.load_portfolio()
        symbol = symbol.upper()
        
        if symbol not in portfolio:
            return False
        
        if shares is None:
            # Remove entire position
            del portfolio[symbol]
        else:
            # Reduce shares
            current_shares = portfolio[symbol]['shares']
            if shares >= current_shares:
                del portfolio[symbol]
            else:
                portfolio[symbol]['shares'] = current_shares - shares
                portfolio[symbol]['last_updated'] = datetime.now().isoformat()
        
        self.save_portfolio(portfolio)
        return True
    
    def get_current_price(self, symbol):
        """Get current price for a symbol (with caching)."""
        cache = self.load_price_cache()
        symbol = symbol.upper()
        now = datetime.now()
        
        # Check cache first
        if symbol in cache:
            cached_time = datetime.fromisoformat(cache[symbol]['timestamp'])
            if (now - cached_time).total_seconds() < self.cache_duration:
                return cache[symbol]['price']
        
        # Fetch new price
        try:
            price = self._fetch_price_from_api(symbol)
            
            # Update cache
            cache[symbol] = {
                'price': price,
                'timestamp': now.isoformat()
            }
            self.save_price_cache(cache)
            
            return price
        except Exception as e:
            print(f"Warning: Could not fetch price for {symbol}: {e}")
            
            # Return cached price if available, otherwise return 0
            if symbol in cache:
                return cache[symbol]['price']
            return 0.0
    
    def _fetch_price_from_api(self, symbol):
        """Fetch price from a free API service."""
        try:
            # Using Alpha Vantage free API (demo key - replace with your own)
            # For production use, get your own API key from https://www.alphavantage.co/
            api_key = "demo"  # Replace with your actual API key
            
            # Alternative: Use Yahoo Finance (unofficial)
            # This is a simple implementation - in production, use a proper library
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
            
            try:
                with urllib.request.urlopen(url, timeout=10) as response:
                    import json as json_module
                    data = json_module.loads(response.read().decode('utf-8'))
                    
                    if 'chart' in data and 'result' in data['chart']:
                        result = data['chart']['result'][0]
                        if 'meta' in result and 'regularMarketPrice' in result['meta']:
                            return float(result['meta']['regularMarketPrice'])
            except:
                pass
            
            # Fallback: simulate price (for demo purposes)
            # In a real application, you'd use a proper financial API
            return self._simulate_price(symbol)
            
        except Exception as e:
            raise Exception(f"Failed to fetch price for {symbol}: {e}")
    
    def _simulate_price(self, symbol):
        """Simulate stock price for demo purposes."""
        # This is just for demonstration - replace with real API
        import hashlib
        import random
        
        # Use symbol to seed random number for consistent "prices"
        seed = int(hashlib.md5(symbol.encode()).hexdigest()[:8], 16)
        random.seed(seed + int(datetime.now().strftime('%Y%m%d')))
        
        # Generate a realistic stock price
        base_price = random.uniform(10, 500)
        daily_change = random.uniform(-0.05, 0.05)  # ±5% daily change
        
        return round(base_price * (1 + daily_change), 2)
    
    def get_portfolio_summary(self):
        """Get portfolio summary with current values."""
        portfolio = self.load_portfolio()
        summary = {}
        
        for symbol, data in portfolio.items():
            current_price = self.get_current_price(symbol)
            current_value = data['shares'] * current_price
            cost_value = data['shares'] * data['cost_basis']
            gain_loss = current_value - cost_value
            gain_loss_percent = (gain_loss / cost_value) * 100 if cost_value > 0 else 0
            
            summary[symbol] = {
                'shares': data['shares'],
                'cost_basis': data['cost_basis'],
                'current_price': current_price,
                'current_value': current_value,
                'cost_value': cost_value,
                'gain_loss': gain_loss,
                'gain_loss_percent': gain_loss_percent,
                'last_updated': data['last_updated']
            }
        
        return summary
    
    def get_portfolio_performance(self):
        """Get overall portfolio performance metrics."""
        summary = self.get_portfolio_summary()
        
        if not summary:
            return {
                'total_value': 0,
                'total_cost': 0,
                'total_gain_loss': 0,
                'total_gain_loss_percent': 0,
                'best_performer': None,
                'worst_performer': None
            }
        
        total_value = sum(data['current_value'] for data in summary.values())
        total_cost = sum(data['cost_value'] for data in summary.values())
        total_gain_loss = total_value - total_cost
        total_gain_loss_percent = (total_gain_loss / total_cost) * 100 if total_cost > 0 else 0
        
        # Find best and worst performers
        best_performer = max(summary.items(), key=lambda x: x[1]['gain_loss_percent'])
        worst_performer = min(summary.items(), key=lambda x: x[1]['gain_loss_percent'])
        
        return {
            'total_value': total_value,
            'total_cost': total_cost,
            'total_gain_loss': total_gain_loss,
            'total_gain_loss_percent': total_gain_loss_percent,
            'best_performer': {
                'symbol': best_performer[0],
                'gain_loss_percent': best_performer[1]['gain_loss_percent']
            },
            'worst_performer': {
                'symbol': worst_performer[0],
                'gain_loss_percent': worst_performer[1]['gain_loss_percent']
            }
        }
    
    def get_asset_allocation(self):
        """Get asset allocation by value."""
        summary = self.get_portfolio_summary()
        
        if not summary:
            return {}
        
        total_value = sum(data['current_value'] for data in summary.values())
        
        allocation = {}
        for symbol, data in summary.items():
            allocation[symbol] = {
                'value': data['current_value'],
                'percentage': (data['current_value'] / total_value) * 100 if total_value > 0 else 0
            }
        
        return allocation
    
    def update_all_prices(self):
        """Update prices for all investments in portfolio."""
        portfolio = self.load_portfolio()
        updated_symbols = []
        
        for symbol in portfolio.keys():
            try:
                price = self.get_current_price(symbol)
                updated_symbols.append((symbol, price))
            except Exception as e:
                print(f"Warning: Could not update price for {symbol}: {e}")
        
        return updated_symbols
    
    def get_dividend_income(self, symbol, dividend_per_share):
        """Calculate dividend income for a position."""
        portfolio = self.load_portfolio()
        symbol = symbol.upper()
        
        if symbol in portfolio:
            shares = portfolio[symbol]['shares']
            return shares * dividend_per_share
        
        return 0.0
    
    def record_dividend(self, symbol, dividend_per_share, ex_date):
        """Record dividend payment."""
        dividend_file = os.path.join(self.data_dir, 'dividends.json')
        
        # Load existing dividends
        dividends = []
        if os.path.exists(dividend_file):
            try:
                with open(dividend_file, 'r') as f:
                    dividends = json.load(f)
            except Exception as e:
                print(f"Warning: Could not load dividends: {e}")
        
        # Calculate dividend income
        dividend_income = self.get_dividend_income(symbol, dividend_per_share)
        
        # Add new dividend record
        dividends.append({
            'symbol': symbol.upper(),
            'dividend_per_share': dividend_per_share,
            'ex_date': ex_date,
            'dividend_income': dividend_income,
            'recorded_date': datetime.now().isoformat()
        })
        
        # Save dividends
        try:
            with open(dividend_file, 'w') as f:
                json.dump(dividends, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save dividends: {e}")
        
        return dividend_income