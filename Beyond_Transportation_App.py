#!/usr/bin/env python3
"""
Beyond Transportation - Professional Desktop Application
Owner: Hatem
Company: Beyond Transportation
Version: 1.0
"""

import sys
import sqlite3
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QTableWidget, QTableWidgetItem, QLabel, QPushButton,
    QComboBox, QLineEdit, QSpinBox, QFileDialog, QMessageBox, QProgressBar,
    QDateEdit, QDialog, QInputDialog, QHeaderView
)
from PyQt5.QtCore import Qt, QDate, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QColor, QIcon, QPixmap, QPalette
from PyQt5.QtChart import QChart, QChartView, QPieSeries, QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis
from PyQt5.QtCore import QTimer
import plotly.express as px
import plotly.graph_objects as go

# ============================================================================
# MAIN APPLICATION WINDOW
# ============================================================================

class BeyondTransportationApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db_path = "/workspace/beyond_transportation.db"
        self.init_ui()
        self.load_data()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Beyond Transportation - Management System | Owner: Hatem")
        self.setGeometry(100, 100, 1400, 900)
        
        # Set color scheme
        self.apply_style()
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        
        # Header
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Tab Widget
        self.tabs = QTabWidget()
        self.tabs.addTab(self.create_dashboard_tab(), "📊 Dashboard")
        self.tabs.addTab(self.create_regional_tab(), "📈 Regional Summary")
        self.tabs.addTab(self.create_drivers_tab(), "👥 Drivers")
        self.tabs.addTab(self.create_trips_tab(), "🔍 Trips")
        self.tabs.addTab(self.create_analysis_tab(), "📉 Analysis")
        self.tabs.addTab(self.create_settings_tab(), "⚙️ Settings")
        
        main_layout.addWidget(self.tabs)
        
        # Footer
        footer = self.create_footer()
        main_layout.addWidget(footer)
        
        central_widget.setLayout(main_layout)
        
    def apply_style(self):
        """Apply professional styling"""
        style = """
        QMainWindow {
            background-color: #f5f5f5;
        }
        QTabWidget::pane {
            border: 1px solid #cccccc;
        }
        QTabBar::tab {
            background-color: #e0e0e0;
            color: #333333;
            padding: 8px 20px;
            margin-right: 2px;
            border: 1px solid #cccccc;
            border-bottom: none;
        }
        QTabBar::tab:selected {
            background-color: #1F4E78;
            color: white;
        }
        QLabel {
            color: #333333;
        }
        QPushButton {
            background-color: #1F4E78;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #2E6BA6;
        }
        QTableWidget {
            background-color: white;
            alternate-background-color: #f9f9f9;
            gridline-color: #cccccc;
            border: 1px solid #cccccc;
        }
        QHeaderView::section {
            background-color: #1F4E78;
            color: white;
            padding: 5px;
            border: none;
        }
        QComboBox, QLineEdit, QSpinBox, QDateEdit {
            border: 1px solid #cccccc;
            border-radius: 4px;
            padding: 5px;
            background-color: white;
        }
        """
        self.setStyleSheet(style)
        
    def create_header(self):
        """Create header widget"""
        header_widget = QWidget()
        header_layout = QHBoxLayout()
        
        # Logo/Title
        title_label = QLabel("Beyond Transportation")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #1F4E78;")
        
        subtitle_label = QLabel("Professional Fleet Management System")
        subtitle_font = QFont()
        subtitle_font.setPointSize(10)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setStyleSheet("color: #666666;")
        
        owner_label = QLabel("Owner: Hatem | Company: Beyond Transportation")
        owner_font = QFont()
        owner_font.setPointSize(9)
        owner_font.setItalic(True)
        owner_label.setFont(owner_font)
        owner_label.setStyleSheet("color: #999999;")
        
        # Left side - Info
        info_layout = QVBoxLayout()
        info_layout.addWidget(title_label)
        info_layout.addWidget(subtitle_label)
        info_layout.addWidget(owner_label)
        
        header_layout.addLayout(info_layout)
        header_layout.addStretch()
        
        # Right side - Quick stats
        stats_layout = QVBoxLayout()
        
        self.stats_labels = {}
        stats = ["Drivers", "Trips", "Revenue", "Profit", "Margin %"]
        for stat in stats:
            label = QLabel(f"{stat}: Loading...")
            label.setStyleSheet("color: #1F4E78; font-weight: bold;")
            self.stats_labels[stat] = label
            stats_layout.addWidget(label)
        
        header_layout.addLayout(stats_layout)
        
        header_widget.setLayout(header_layout)
        header_widget.setStyleSheet("background-color: white; border-bottom: 2px solid #1F4E78; padding: 15px;")
        
        return header_widget
    
    def create_footer(self):
        """Create footer widget"""
        footer = QLabel(f"Beyond Transportation v1.0 | Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | © Hatem")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("background-color: #1F4E78; color: white; padding: 10px; font-size: 9pt;")
        return footer
    
    def create_dashboard_tab(self):
        """Create dashboard tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Executive Dashboard")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Metrics grid
        metrics_layout = QHBoxLayout()
        
        self.metric_widgets = {}
        metrics = [
            ("Total Drivers", "123", "#4CAF50"),
            ("Total Trips", "677", "#2196F3"),
            ("Total Revenue", "$57,247", "#FF9800"),
            ("Total Profit", "$4,757", "#9C27B0"),
            ("Profit Margin", "8.3%", "#F44336"),
        ]
        
        for metric_name, metric_value, color in metrics:
            metric_widget = self.create_metric_card(metric_name, metric_value, color)
            self.metric_widgets[metric_name] = metric_widget
            metrics_layout.addWidget(metric_widget)
        
        layout.addLayout(metrics_layout)
        layout.addSpacing(20)
        
        # Charts
        charts_layout = QHBoxLayout()
        
        # Regional pie chart
        regional_label = QLabel("Revenue by Region")
        regional_label.setStyleSheet("font-weight: bold; font-size: 12pt;")
        charts_layout.addWidget(regional_label)
        
        layout.addLayout(charts_layout)
        layout.addStretch()
        
        widget.setLayout(layout)
        return widget
    
    def create_metric_card(self, name, value, color):
        """Create a metric card widget"""
        widget = QWidget()
        widget.setStyleSheet(f"background-color: {color}; border-radius: 8px; padding: 15px;")
        
        layout = QVBoxLayout()
        
        name_label = QLabel(name)
        name_label.setStyleSheet("color: white; font-size: 10pt;")
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Arial", 18, QFont.Bold))
        value_label.setStyleSheet("color: white;")
        
        layout.addWidget(name_label)
        layout.addWidget(value_label)
        
        widget.setLayout(layout)
        widget.setMinimumHeight(120)
        
        return widget
    
    def create_regional_tab(self):
        """Create regional summary tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Regional Performance Summary")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Table
        self.regional_table = QTableWidget()
        self.regional_table.setColumnCount(9)
        self.regional_table.setHorizontalHeaderLabels([
            "Region", "Drivers", "Trips", "Miles", "Gross Revenue", 
            "Payments", "Deductions", "Profit", "Margin %"
        ])
        self.regional_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.regional_table.setAlternatingRowColors(True)
        
        layout.addWidget(self.regional_table)
        
        widget.setLayout(layout)
        return widget
    
    def create_drivers_tab(self):
        """Create drivers tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Driver Master Database")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Filters
        filter_layout = QHBoxLayout()
        
        search_label = QLabel("Search Driver:")
        self.driver_search = QLineEdit()
        self.driver_search.setPlaceholderText("Enter driver name...")
        
        region_label = QLabel("Filter by Region:")
        self.region_filter = QComboBox()
        self.region_filter.addItem("All Regions")
        
        search_btn = QPushButton("Search")
        search_btn.clicked.connect(self.search_drivers)
        
        filter_layout.addWidget(search_label)
        filter_layout.addWidget(self.driver_search)
        filter_layout.addWidget(region_label)
        filter_layout.addWidget(self.region_filter)
        filter_layout.addWidget(search_btn)
        filter_layout.addStretch()
        
        layout.addLayout(filter_layout)
        
        # Table
        self.drivers_table = QTableWidget()
        self.drivers_table.setColumnCount(8)
        self.drivers_table.setHorizontalHeaderLabels([
            "Driver Name", "Regions", "Trips", "Miles", "Gross", 
            "Payments", "Profit", "Margin %"
        ])
        self.drivers_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.drivers_table.setAlternatingRowColors(True)
        
        layout.addWidget(self.drivers_table)
        
        widget.setLayout(layout)
        return widget
    
    def create_trips_tab(self):
        """Create trips tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Trip Details")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Filters
        filter_layout = QHBoxLayout()
        
        region_label = QLabel("Region:")
        self.trips_region = QComboBox()
        
        driver_label = QLabel("Driver:")
        self.trips_driver = QLineEdit()
        self.trips_driver.setPlaceholderText("Search driver...")
        
        min_profit_label = QLabel("Min Profit ($):")
        self.trips_min_profit = QSpinBox()
        self.trips_min_profit.setMinimum(-10000)
        
        filter_btn = QPushButton("Filter")
        filter_btn.clicked.connect(self.filter_trips)
        
        filter_layout.addWidget(region_label)
        filter_layout.addWidget(self.trips_region)
        filter_layout.addWidget(driver_label)
        filter_layout.addWidget(self.trips_driver)
        filter_layout.addWidget(min_profit_label)
        filter_layout.addWidget(self.trips_min_profit)
        filter_layout.addWidget(filter_btn)
        filter_layout.addStretch()
        
        layout.addLayout(filter_layout)
        
        # Table
        self.trips_table = QTableWidget()
        self.trips_table.setColumnCount(8)
        self.trips_table.setHorizontalHeaderLabels([
            "Driver", "Region", "Trips", "Miles", "Gross", "Payment", "Profit", "Margin %"
        ])
        self.trips_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.trips_table.setAlternatingRowColors(True)
        
        layout.addWidget(self.trips_table)
        
        widget.setLayout(layout)
        return widget
    
    def create_analysis_tab(self):
        """Create analysis tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Comparative Analysis & Trends")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Analysis options
        options_layout = QHBoxLayout()
        
        analysis_label = QLabel("Analysis Type:")
        self.analysis_type = QComboBox()
        self.analysis_type.addItems([
            "Regional Comparison",
            "Driver Performance",
            "Weekly Trends",
            "Profit Analysis"
        ])
        
        generate_btn = QPushButton("Generate Report")
        generate_btn.clicked.connect(self.generate_analysis)
        
        export_btn = QPushButton("Export to CSV")
        export_btn.clicked.connect(self.export_analysis)
        
        options_layout.addWidget(analysis_label)
        options_layout.addWidget(self.analysis_type)
        options_layout.addWidget(generate_btn)
        options_layout.addWidget(export_btn)
        options_layout.addStretch()
        
        layout.addLayout(options_layout)
        
        # Results display
        self.analysis_table = QTableWidget()
        self.analysis_table.setAlternatingRowColors(True)
        
        layout.addWidget(self.analysis_table)
        
        widget.setLayout(layout)
        return widget
    
    def create_settings_tab(self):
        """Create settings tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Settings & Data Management")
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Data section
        data_label = QLabel("Data Management")
        data_label.setStyleSheet("font-weight: bold; font-size: 11pt; color: #1F4E78;")
        layout.addWidget(data_label)
        
        data_layout = QHBoxLayout()
        
        reload_btn = QPushButton("Reload Data from Database")
        reload_btn.clicked.connect(self.load_data)
        
        backup_btn = QPushButton("Backup Database")
        backup_btn.clicked.connect(self.backup_database)
        
        export_excel_btn = QPushButton("Export to Excel")
        export_excel_btn.clicked.connect(self.export_to_excel)
        
        data_layout.addWidget(reload_btn)
        data_layout.addWidget(backup_btn)
        data_layout.addWidget(export_excel_btn)
        data_layout.addStretch()
        
        layout.addLayout(data_layout)
        layout.addSpacing(20)
        
        # System info
        info_label = QLabel("System Information")
        info_label.setStyleSheet("font-weight: bold; font-size: 11pt; color: #1F4E78;")
        layout.addWidget(info_label)
        
        info_text = QLabel("""
        Application: Beyond Transportation Management System
        Owner: Hatem
        Company: Beyond Transportation
        Version: 1.0
        Database: SQLite (beyond_transportation.db)
        Data Last Updated: June 16, 2026
        
        Regions: OR, WA, NE, IL, AZ, Richmond, Northern-CA, Cross-Borders
        Total Drivers: 123 (Consolidated)
        Total Trips: 1,085
        Gross Revenue: $57,247
        Company Profit: $4,757
        """)
        info_text.setStyleSheet("background-color: #f5f5f5; padding: 15px; border: 1px solid #cccccc; border-radius: 4px;")
        layout.addWidget(info_text)
        
        layout.addStretch()
        
        widget.setLayout(layout)
        return widget
    
    def load_data(self):
        """Load data from database"""
        try:
            conn = sqlite3.connect(self.db_path)
            
            # Load regional data
            regional_query = """
            SELECT region, num_drivers, num_trips, total_miles, gross_revenue, 
                   total_payments, (gross_revenue - total_payments) as deductions,
                   profit, profit_margin_percent
            FROM regional_performance
            ORDER BY profit DESC
            """
            regional_df = pd.read_sql(regional_query, conn)
            self.populate_regional_table(regional_df)
            
            # Load driver data
            driver_query = """
            SELECT driver_name, num_trips, total_miles, gross_revenue, payment, 
                   profit, profit_margin_percent
            FROM driver_performance
            LIMIT 100
            """
            driver_df = pd.read_sql(driver_query, conn)
            self.populate_drivers_table(driver_df)
            
            # Load trip data
            trip_query = """
            SELECT driver_name, region, num_trips, miles, gross_revenue, payment, 
                   profit, profit_percent
            FROM trip_details
            LIMIT 200
            """
            trip_df = pd.read_sql(trip_query, conn)
            self.populate_trips_table(trip_df)
            
            # Update stats
            stats_query = "SELECT * FROM weekly_summary ORDER BY week_starting DESC LIMIT 1"
            stats_df = pd.read_sql(stats_query, conn)
            if not stats_df.empty:
                row = stats_df.iloc[0]
                self.stats_labels["Drivers"].setText(f"Drivers: {row['total_drivers']}")
                self.stats_labels["Trips"].setText(f"Trips: {int(row['total_trips'])}")
                self.stats_labels["Revenue"].setText(f"Revenue: ${row['total_gross_revenue']:,.0f}")
                self.stats_labels["Profit"].setText(f"Profit: ${row['total_profit']:,.0f}")
                self.stats_labels["Margin %"].setText(f"Margin: {row['profit_margin_percent']:.1f}%")
            
            # Populate region filter
            regions = regional_df['region'].unique().tolist()
            self.region_filter.clear()
            self.region_filter.addItem("All Regions")
            self.region_filter.addItems(regions)
            
            self.trips_region.clear()
            self.trips_region.addItem("All Regions")
            self.trips_region.addItems(regions)
            
            conn.close()
            
            QMessageBox.information(self, "Success", "Data loaded successfully!")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load data: {str(e)}")
    
    def populate_regional_table(self, df):
        """Populate regional table"""
        self.regional_table.setRowCount(len(df))
        
        for row_idx, (idx, row) in enumerate(df.iterrows()):
            columns = ["region", "num_drivers", "num_trips", "total_miles", "gross_revenue",
                      "total_payments", "deductions", "profit", "profit_margin_percent"]
            
            for col_idx, col in enumerate(columns):
                value = row[col]
                
                if col in ["gross_revenue", "total_payments", "deductions", "profit"]:
                    text = f"${value:,.0f}"
                elif col == "profit_margin_percent":
                    text = f"{value:.1f}%"
                else:
                    text = str(value)
                
                item = QTableWidgetItem(text)
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                
                # Color code profit
                if col == "profit" and value < 0:
                    item.setBackground(QColor("#ffcccc"))
                elif col == "profit" and value > 0:
                    item.setBackground(QColor("#ccffcc"))
                
                self.regional_table.setItem(row_idx, col_idx, item)
    
    def populate_drivers_table(self, df):
        """Populate drivers table"""
        self.drivers_table.setRowCount(len(df))
        
        for row_idx, (idx, row) in enumerate(df.iterrows()):
            columns = ["driver_name", "num_trips", "total_miles", "gross_revenue",
                      "payment", "profit", "profit_margin_percent"]
            
            for col_idx, col in enumerate(columns):
                value = row[col]
                
                if col in ["gross_revenue", "payment", "profit"]:
                    text = f"${value:,.0f}"
                elif col == "profit_margin_percent":
                    text = f"{value:.1f}%"
                else:
                    text = str(value)
                
                item = QTableWidgetItem(text)
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                
                self.drivers_table.setItem(row_idx, col_idx, item)
    
    def populate_trips_table(self, df):
        """Populate trips table"""
        self.trips_table.setRowCount(len(df))
        
        for row_idx, (idx, row) in enumerate(df.iterrows()):
            columns = ["driver_name", "region", "num_trips", "miles", "gross_revenue",
                      "payment", "profit", "profit_percent"]
            
            for col_idx, col in enumerate(columns):
                value = row[col]
                
                if col in ["gross_revenue", "payment", "profit"]:
                    text = f"${value:,.0f}"
                elif col == "profit_percent":
                    text = f"{value:.1f}%"
                else:
                    text = str(value)
                
                item = QTableWidgetItem(text)
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                
                self.trips_table.setItem(row_idx, col_idx, item)
    
    def search_drivers(self):
        """Search for drivers"""
        search_term = self.driver_search.text().lower()
        region_filter = self.region_filter.currentText()
        
        try:
            conn = sqlite3.connect(self.db_path)
            query = "SELECT * FROM driver_performance WHERE driver_name LIKE ?"
            params = [f"%{search_term}%"]
            
            if region_filter != "All Regions":
                query += " AND region = ?"
                params.append(region_filter)
            
            df = pd.read_sql(query, conn, params=params)
            conn.close()
            
            self.populate_drivers_table(df)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Search failed: {str(e)}")
    
    def filter_trips(self):
        """Filter trips"""
        region = self.trips_region.currentText()
        driver = self.trips_driver.text().lower()
        min_profit = self.trips_min_profit.value()
        
        try:
            conn = sqlite3.connect(self.db_path)
            query = "SELECT * FROM trip_details WHERE profit >= ?"
            params = [min_profit]
            
            if region != "All Regions":
                query += " AND region = ?"
                params.append(region)
            
            if driver:
                query += " AND driver_name LIKE ?"
                params.append(f"%{driver}%")
            
            df = pd.read_sql(query, conn, params=params)
            conn.close()
            
            self.populate_trips_table(df)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Filter failed: {str(e)}")
    
    def generate_analysis(self):
        """Generate analysis report"""
        analysis_type = self.analysis_type.currentText()
        
        try:
            conn = sqlite3.connect(self.db_path)
            
            if analysis_type == "Regional Comparison":
                query = """
                SELECT region, num_drivers, num_trips, gross_revenue, profit, 
                       profit_margin_percent
                FROM regional_performance
                ORDER BY profit DESC
                """
                df = pd.read_sql(query, conn)
                columns = ["Region", "Drivers", "Trips", "Revenue", "Profit", "Margin %"]
            
            elif analysis_type == "Driver Performance":
                query = """
                SELECT driver_name, num_trips, gross_revenue, profit, profit_margin_percent
                FROM driver_performance
                ORDER BY profit DESC
                LIMIT 50
                """
                df = pd.read_sql(query, conn)
                columns = ["Driver", "Trips", "Revenue", "Profit", "Margin %"]
            
            else:
                df = pd.DataFrame()
                columns = []
            
            conn.close()
            
            # Display in table
            self.analysis_table.setColumnCount(len(columns))
            self.analysis_table.setHorizontalHeaderLabels(columns)
            self.analysis_table.setRowCount(len(df))
            
            for row_idx, (idx, row) in enumerate(df.iterrows()):
                for col_idx, val in enumerate(row):
                    item = QTableWidgetItem(str(val))
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                    self.analysis_table.setItem(row_idx, col_idx, item)
            
            QMessageBox.information(self, "Success", f"Analysis generated: {analysis_type}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Analysis failed: {str(e)}")
    
    def export_analysis(self):
        """Export analysis to CSV"""
        filename, _ = QFileDialog.getSaveFileName(self, "Export Analysis", "", "CSV Files (*.csv)")
        
        if filename:
            try:
                # Get data from table
                rows = self.analysis_table.rowCount()
                cols = self.analysis_table.columnCount()
                
                data = []
                headers = [self.analysis_table.horizontalHeaderItem(i).text() for i in range(cols)]
                data.append(headers)
                
                for row in range(rows):
                    row_data = []
                    for col in range(cols):
                        item = self.analysis_table.item(row, col)
                        row_data.append(item.text() if item else "")
                    data.append(row_data)
                
                # Write to CSV
                df = pd.DataFrame(data[1:], columns=data[0])
                df.to_csv(filename, index=False)
                
                QMessageBox.information(self, "Success", f"Data exported to:\n{filename}")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Export failed: {str(e)}")
    
    def export_to_excel(self):
        """Export all data to Excel"""
        filename, _ = QFileDialog.getSaveFileName(self, "Export to Excel", "", "Excel Files (*.xlsx)")
        
        if filename:
            try:
                conn = sqlite3.connect(self.db_path)
                
                # Create Excel writer
                with pd.ExcelWriter(filename, engine='openpyxl') as writer:
                    # Export each table
                    pd.read_sql("SELECT * FROM regional_performance", conn).to_excel(
                        writer, sheet_name="Regional", index=False)
                    pd.read_sql("SELECT * FROM driver_performance LIMIT 200", conn).to_excel(
                        writer, sheet_name="Drivers", index=False)
                    pd.read_sql("SELECT * FROM trip_details LIMIT 500", conn).to_excel(
                        writer, sheet_name="Trips", index=False)
                
                conn.close()
                
                QMessageBox.information(self, "Success", f"Data exported to:\n{filename}")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Export failed: {str(e)}")
    
    def backup_database(self):
        """Backup database"""
        try:
            backup_dir, _ = QFileDialog.getSaveFileName(
                self, "Backup Database", 
                f"beyond_transportation_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db",
                "Database Files (*.db)"
            )
            
            if backup_dir:
                import shutil
                shutil.copy(self.db_path, backup_dir)
                QMessageBox.information(self, "Success", f"Database backed up to:\n{backup_dir}")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Backup failed: {str(e)}")


# ============================================================================
# MAIN
# ============================================================================

def main():
    app = QApplication(sys.argv)
    window = BeyondTransportationApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
