
"""
Beyond Transportation Analytics Module
Database-backed analytics and reporting
"""

import sqlite3
import pandas as pd
from datetime import datetime, timedelta

class TransportationAnalytics:
    def __init__(self, db_path="/workspace/beyond_transportation.db"):
        self.db_path = db_path
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def get_weekly_summary(self, limit=10):
        """Get recent weekly summaries"""
        conn = self.get_connection()
        query = """
        SELECT week_starting, week_ending, total_drivers, total_trips, 
               total_gross_revenue, total_profit, profit_margin_percent
        FROM weekly_summary
        ORDER BY week_starting DESC
        LIMIT ?
        """
        return pd.read_sql(query, conn, params=(limit,))
    
    def get_region_performance(self, week_id=None):
        """Get regional performance data"""
        conn = self.get_connection()
        if week_id:
            query = """
            SELECT region, num_drivers, num_trips, gross_revenue, 
                   profit, profit_margin_percent
            FROM regional_performance
            WHERE week_id = ?
            ORDER BY profit DESC
            """
            return pd.read_sql(query, conn, params=(week_id,))
        else:
            query = """
            SELECT * FROM vw_region_trend LIMIT 50
            """
            return pd.read_sql(query, conn)
    
    def get_driver_ranking(self, limit=20):
        """Get top performing drivers"""
        conn = self.get_connection()
        query = """
        SELECT * FROM vw_top_performers LIMIT ?
        """
        return pd.read_sql(query, conn, params=(limit,))
    
    def get_week_comparison(self, weeks=4):
        """Compare last N weeks"""
        conn = self.get_connection()
        query = """
        SELECT week_starting, total_drivers, total_trips, total_gross_revenue,
               total_profit, profit_margin_percent
        FROM weekly_summary
        ORDER BY week_starting DESC
        LIMIT ?
        """
        return pd.read_sql(query, conn, params=(weeks,))
    
    def get_region_trend(self, region=None):
        """Get trend for a specific region"""
        conn = self.get_connection()
        if region:
            query = """
            SELECT week_starting, num_drivers, num_trips, gross_revenue, profit
            FROM vw_region_trend
            WHERE region = ?
            ORDER BY week_starting DESC
            """
            return pd.read_sql(query, conn, params=(region,))
        else:
            query = "SELECT * FROM vw_region_trend ORDER BY week_starting DESC LIMIT 50"
            return pd.read_sql(query, conn)
    
    def add_weekly_data(self, week_data):
        """Add new week's data"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT INTO weekly_summary 
        (week_starting, week_ending, total_drivers, total_regions, total_trips, 
         total_miles, total_gross_revenue, total_payments, total_profit, profit_margin_percent)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, tuple(week_data.values()))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_alerts(self):
        """Get performance alerts"""
        alerts = []
        conn = self.get_connection()
        
        # Alert: Low margin regions
        low_margin = pd.read_sql("""
        SELECT region, profit_margin_percent 
        FROM regional_performance 
        WHERE profit_margin_percent < 5
        """, conn)
        
        if not low_margin.empty:
            for _, row in low_margin.iterrows():
                alerts.append({
                    'type': 'warning',
                    'message': f"{row['region']} has low margin: {row['profit_margin_percent']:.1f}%"
                })
        
        return alerts

# Example usage
if __name__ == "__main__":
    analytics = TransportationAnalytics()
    
    # Get recent weeks
    recent = analytics.get_weekly_summary(5)
    print(recent)
    
    # Get top drivers
    top_drivers = analytics.get_driver_ranking(10)
    print(top_drivers)
