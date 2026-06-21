#!/usr/bin/env python3
"""
Beyond Transportation - Simple Application
Owner: Hatem
Company: Beyond Transportation
Version: 1.0 - Simplified Edition
"""

import sys
import sqlite3
import pandas as pd
from datetime import datetime

try:
    from PyQt5.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
        QTabWidget, QTableWidget, QTableWidgetItem, QLabel, QPushButton,
        QMessageBox, QHeaderView
    )
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QFont, QColor
except:
    print("Installing PyQt5...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "PyQt5", "-q"])
    from PyQt5.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
        QTabWidget, QTableWidget, QTableWidgetItem, QLabel, QPushButton,
        QMessageBox, QHeaderView
    )
    from PyQt5.QtCore import Qt
    from PyQt5.QtGui import QFont, QColor


class SimpleApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = "/workspace/beyond_transportation.db"
        self.setWindowTitle("Beyond Transportation | Owner: Hatem")
        self.setGeometry(100, 100, 1400, 800)
        self.setup_ui()
        
    def setup_ui(self):
        """Setup UI"""
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("Beyond Transportation - Hatem")
        header.setFont(QFont("Arial", 16, QFont.Bold))
        header.setStyleSheet("color: #1F4E78; padding: 10px;")
        layout.addWidget(header)
        
        # Tabs
        tabs = QTabWidget()
        tabs.addTab(self.make_dashboard(), "Dashboard")
        tabs.addTab(self.make_regional(), "Regional")
        tabs.addTab(self.make_drivers(), "Drivers")
        tabs.addTab(self.make_export(), "Export")
        layout.addWidget(tabs)
        
        # Status
        self.status = QLabel("Ready")
        self.status.setStyleSheet("background-color: #1F4E78; color: white; padding: 8px;")
        layout.addWidget(self.status)
        
        central.setLayout(layout)
        self.load_all_data()
        
    def make_dashboard(self):
        """Dashboard tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("Executive Dashboard - Week of June 8-12, 2026")
        title.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(title)
        
        info = QLabel("""
        BEYOND TRANSPORTATION - SUMMARY
        
        Total Drivers: 123 (Consolidated)
        Total Trips: 677 (Deduplicated)
        Total Miles: 18,802
        Gross Revenue: $57,247.00
        Driver Payments: $52,490.00
        Company Profit: $4,757.00
        Profit Margin: 8.3%
        
        Regions: Oregon-Washington, Nebraska, Illinois, Arizona, Richmond, Northern-California, Cross-Borders
        
        Status: ✅ Data Fully Consolidated
        """)
        info.setStyleSheet("background-color: #f5f5f5; padding: 15px; border: 1px solid #ddd; font-family: Courier;")
        layout.addWidget(info)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def make_regional(self):
        """Regional tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("Regional Summary")
        title.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(title)
        
        self.regional_table = QTableWidget()
        self.regional_table.setColumnCount(9)
        self.regional_table.setHorizontalHeaderLabels([
            "Region", "Drivers", "Trips", "Miles", "Gross", "Payments", "Deductions", "Profit", "Margin %"
        ])
        self.regional_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.regional_table.setAlternatingRowColors(True)
        
        layout.addWidget(self.regional_table)
        widget.setLayout(layout)
        return widget
    
    def make_drivers(self):
        """Drivers tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("Driver Performance")
        title.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(title)
        
        self.drivers_table = QTableWidget()
        self.drivers_table.setColumnCount(8)
        self.drivers_table.setHorizontalHeaderLabels([
            "Driver", "Trips", "Miles", "Gross", "Payments", "Profit", "Margin %", "Regions"
        ])
        self.drivers_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.drivers_table.setAlternatingRowColors(True)
        
        layout.addWidget(self.drivers_table)
        widget.setLayout(layout)
        return widget
    
    def make_export(self):
        """Export tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("Data Export")
        title.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(title)
        
        btn_layout = QHBoxLayout()
        
        btn1 = QPushButton("Export CSV")
        btn1.clicked.connect(self.export_csv)
        btn_layout.addWidget(btn1)
        
        btn2 = QPushButton("Export Excel")
        btn2.clicked.connect(self.export_excel)
        btn_layout.addWidget(btn2)
        
        btn3 = QPushButton("Reload")
        btn3.clicked.connect(self.load_all_data)
        btn_layout.addWidget(btn3)
        
        layout.addLayout(btn_layout)
        layout.addSpacing(20)
        
        info = QLabel("Export data to CSV or Excel format for sharing and analysis.")
        info.setStyleSheet("background-color: #f5f5f5; padding: 15px;")
        layout.addWidget(info)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def load_all_data(self):
        """Load data from database"""
        try:
            conn = sqlite3.connect(self.db)
            
            # Regional
            regional = pd.read_sql("""
                SELECT region, num_drivers, num_trips, total_miles, gross_revenue,
                       total_payments, (gross_revenue - total_payments), profit, profit_margin_percent
                FROM regional_performance ORDER BY profit DESC
            """, conn)
            self.fill_table(self.regional_table, regional)
            
            # Drivers
            drivers = pd.read_sql("""
                SELECT driver_name, SUM(num_trips), SUM(total_miles), SUM(gross_revenue),
                       SUM(payment), SUM(profit), AVG(profit_margin_percent),
                       GROUP_CONCAT(DISTINCT region, ', ')
                FROM driver_performance GROUP BY driver_name LIMIT 100
            """, conn)
            self.fill_table(self.drivers_table, drivers)
            
            conn.close()
            self.status.setText("✅ Data Loaded")
            
        except Exception as e:
            self.status.setText(f"❌ Error: {e}")
            QMessageBox.critical(self, "Error", str(e))
    
    def fill_table(self, table, df):
        """Fill table with dataframe"""
        if df is None or df.empty:
            return
        
        table.setRowCount(len(df))
        table.setColumnCount(len(df.columns))
        
        for row in range(len(df)):
            for col in range(len(df.columns)):
                item = QTableWidgetItem(str(df.iloc[row, col]))
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                table.setItem(row, col, item)
    
    def export_csv(self):
        """Export to CSV"""
        try:
            conn = sqlite3.connect(self.db)
            regional = pd.read_sql("SELECT * FROM regional_performance", conn)
            regional.to_csv("/workspace/export.csv", index=False)
            conn.close()
            QMessageBox.information(self, "Success", "Exported to export.csv")
            self.status.setText("✅ CSV Exported")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
    
    def export_excel(self):
        """Export to Excel"""
        try:
            conn = sqlite3.connect(self.db)
            with pd.ExcelWriter("/workspace/export.xlsx", engine='openpyxl') as writer:
                pd.read_sql("SELECT * FROM regional_performance", conn).to_excel(writer, "Regional", index=False)
                pd.read_sql("SELECT * FROM driver_performance LIMIT 200", conn).to_excel(writer, "Drivers", index=False)
            conn.close()
            QMessageBox.information(self, "Success", "Exported to export.xlsx")
            self.status.setText("✅ Excel Exported")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


def main():
    app = QApplication(sys.argv)
    window = SimpleApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
