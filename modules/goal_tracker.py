"""
Goal Tracker Module
Tracks financial goals and progress towards achieving them.
"""

import json
import os
from datetime import datetime, timedelta
import uuid


class GoalTracker:
    """Tracks financial goals and monitors progress."""
    
    def __init__(self, data_dir):
        """Initialize with data directory."""
        self.data_dir = data_dir
        self.goals_file = os.path.join(data_dir, 'financial_goals.json')
        self.goal_history_file = os.path.join(data_dir, 'goal_history.json')
    
    def load_goals(self):
        """Load goals from file."""
        if os.path.exists(self.goals_file):
            try:
                with open(self.goals_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load goals: {e}")
        return {}
    
    def save_goals(self, goals):
        """Save goals to file."""
        try:
            with open(self.goals_file, 'w') as f:
                json.dump(goals, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save goals: {e}")
    
    def add_goal(self, name, target_amount, target_date, current_amount=0.0, description=""):
        """Add a new financial goal."""
        goals = self.load_goals()
        
        # Generate unique ID for the goal
        goal_id = str(uuid.uuid4())[:8]
        
        # Validate target_date format
        try:
            datetime.strptime(target_date, '%Y-%m-%d')
        except ValueError:
            raise ValueError("Target date must be in YYYY-MM-DD format")
        
        goal = {
            'id': goal_id,
            'name': name,
            'description': description,
            'target_amount': float(target_amount),
            'current_amount': float(current_amount),
            'target_date': target_date,
            'created_date': datetime.now().strftime('%Y-%m-%d'),
            'last_updated': datetime.now().isoformat(),
            'status': 'active'  # active, completed, paused, cancelled
        }
        
        goals[goal_id] = goal
        self.save_goals(goals)
        
        # Record initial progress
        self._record_goal_progress(goal_id, current_amount, "Goal created")
        
        return goal_id
    
    def update_goal_progress(self, goal_id, amount, note="Progress update"):
        """Update progress towards a goal."""
        goals = self.load_goals()
        
        if goal_id not in goals:
            raise ValueError(f"Goal {goal_id} not found")
        
        goals[goal_id]['current_amount'] = float(amount)
        goals[goal_id]['last_updated'] = datetime.now().isoformat()
        
        # Check if goal is completed
        if amount >= goals[goal_id]['target_amount']:
            goals[goal_id]['status'] = 'completed'
        
        self.save_goals(goals)
        
        # Record progress history
        self._record_goal_progress(goal_id, amount, note)
        
        return goals[goal_id]
    
    def add_to_goal(self, goal_id, amount, note="Amount added"):
        """Add amount to a goal's current progress."""
        goals = self.load_goals()
        
        if goal_id not in goals:
            raise ValueError(f"Goal {goal_id} not found")
        
        new_amount = goals[goal_id]['current_amount'] + float(amount)
        return self.update_goal_progress(goal_id, new_amount, note)
    
    def get_goal(self, goal_id):
        """Get specific goal by ID."""
        goals = self.load_goals()
        
        if goal_id not in goals:
            return None
        
        goal = goals[goal_id].copy()
        
        # Add calculated fields
        goal['progress_percent'] = (goal['current_amount'] / goal['target_amount']) * 100
        goal['remaining_amount'] = goal['target_amount'] - goal['current_amount']
        
        # Calculate time-based metrics
        target_date = datetime.strptime(goal['target_date'], '%Y-%m-%d')
        today = datetime.now()
        
        if target_date > today:
            days_remaining = (target_date - today).days
            goal['days_remaining'] = days_remaining
            
            if goal['remaining_amount'] > 0 and days_remaining > 0:
                goal['daily_savings_needed'] = goal['remaining_amount'] / days_remaining
                goal['monthly_savings_needed'] = goal['remaining_amount'] / (days_remaining / 30.44)
            else:
                goal['daily_savings_needed'] = 0
                goal['monthly_savings_needed'] = 0
        else:
            goal['days_remaining'] = 0
            goal['daily_savings_needed'] = 0
            goal['monthly_savings_needed'] = 0
            
            if goal['status'] == 'active':
                goal['status'] = 'overdue'
        
        return goal
    
    def get_all_goals(self):
        """Get all goals with calculated metrics."""
        goals = self.load_goals()
        enhanced_goals = {}
        
        for goal_id in goals:
            enhanced_goals[goal_id] = self.get_goal(goal_id)
        
        return enhanced_goals
    
    def get_active_goals(self):
        """Get only active goals."""
        all_goals = self.get_all_goals()
        return {k: v for k, v in all_goals.items() if v['status'] == 'active'}
    
    def get_completed_goals(self):
        """Get only completed goals."""
        all_goals = self.get_all_goals()
        return {k: v for k, v in all_goals.items() if v['status'] == 'completed'}
    
    def delete_goal(self, goal_id):
        """Delete a goal."""
        goals = self.load_goals()
        
        if goal_id not in goals:
            return False
        
        del goals[goal_id]
        self.save_goals(goals)
        return True
    
    def update_goal_status(self, goal_id, status):
        """Update goal status (active, completed, paused, cancelled)."""
        valid_statuses = ['active', 'completed', 'paused', 'cancelled']
        
        if status not in valid_statuses:
            raise ValueError(f"Status must be one of: {valid_statuses}")
        
        goals = self.load_goals()
        
        if goal_id not in goals:
            raise ValueError(f"Goal {goal_id} not found")
        
        goals[goal_id]['status'] = status
        goals[goal_id]['last_updated'] = datetime.now().isoformat()
        
        self.save_goals(goals)
        
        return goals[goal_id]
    
    def _record_goal_progress(self, goal_id, amount, note):
        """Record progress history for a goal."""
        history = self.load_goal_history()
        
        entry = {
            'goal_id': goal_id,
            'amount': float(amount),
            'note': note,
            'timestamp': datetime.now().isoformat()
        }
        
        history.append(entry)
        self.save_goal_history(history)
    
    def load_goal_history(self):
        """Load goal progress history."""
        if os.path.exists(self.goal_history_file):
            try:
                with open(self.goal_history_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Warning: Could not load goal history: {e}")
        return []
    
    def save_goal_history(self, history):
        """Save goal progress history."""
        try:
            with open(self.goal_history_file, 'w') as f:
                json.dump(history, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save goal history: {e}")
    
    def get_goal_progress_history(self, goal_id):
        """Get progress history for a specific goal."""
        history = self.load_goal_history()
        return [entry for entry in history if entry['goal_id'] == goal_id]
    
    def get_goals_summary(self):
        """Get summary statistics for all goals."""
        all_goals = self.get_all_goals()
        
        if not all_goals:
            return {
                'total_goals': 0,
                'active_goals': 0,
                'completed_goals': 0,
                'total_target_amount': 0,
                'total_current_amount': 0,
                'overall_progress_percent': 0
            }
        
        total_goals = len(all_goals)
        active_goals = len([g for g in all_goals.values() if g['status'] == 'active'])
        completed_goals = len([g for g in all_goals.values() if g['status'] == 'completed'])
        
        total_target = sum(goal['target_amount'] for goal in all_goals.values())
        total_current = sum(goal['current_amount'] for goal in all_goals.values())
        
        overall_progress = (total_current / total_target) * 100 if total_target > 0 else 0
        
        return {
            'total_goals': total_goals,
            'active_goals': active_goals,
            'completed_goals': completed_goals,
            'paused_goals': len([g for g in all_goals.values() if g['status'] == 'paused']),
            'cancelled_goals': len([g for g in all_goals.values() if g['status'] == 'cancelled']),
            'overdue_goals': len([g for g in all_goals.values() if g['status'] == 'overdue']),
            'total_target_amount': total_target,
            'total_current_amount': total_current,
            'total_remaining_amount': total_target - total_current,
            'overall_progress_percent': overall_progress
        }
    
    def get_urgent_goals(self, days_threshold=30):
        """Get goals that are due within the specified days."""
        active_goals = self.get_active_goals()
        urgent_goals = {}
        
        for goal_id, goal in active_goals.items():
            if 0 < goal['days_remaining'] <= days_threshold:
                urgent_goals[goal_id] = goal
        
        return urgent_goals
    
    def suggest_goal_adjustments(self):
        """Suggest adjustments for goals that may be unrealistic."""
        active_goals = self.get_active_goals()
        suggestions = []
        
        for goal_id, goal in active_goals.items():
            # Check if monthly savings needed is very high
            if goal['monthly_savings_needed'] > 0:
                # This is a simple heuristic - you might want to compare with income
                if goal['monthly_savings_needed'] > 2000:  # Arbitrary threshold
                    suggestions.append({
                        'goal_id': goal_id,
                        'goal_name': goal['name'],
                        'type': 'high_monthly_requirement',
                        'current_monthly_needed': goal['monthly_savings_needed'],
                        'suggestion': f"Consider extending target date or reducing target amount. Currently need ${goal['monthly_savings_needed']:.2f}/month."
                    })
            
            # Check if goal is overdue
            if goal['days_remaining'] <= 0 and goal['status'] == 'active':
                suggestions.append({
                    'goal_id': goal_id,
                    'goal_name': goal['name'],
                    'type': 'overdue',
                    'suggestion': "Goal is overdue. Consider updating the target date or marking as completed/cancelled."
                })
        
        return suggestions