# Beyond Transportation - Management System

**Professional Transportation Data Consolidation & Analytics Platform**

---

## 📋 System Overview

This is a comprehensive management system for **Beyond Transportation** that consolidates weekly driver and trip data from multiple regions, removes duplicates, calculates profitability metrics, and provides real-time analytics and reporting.

### Key Features

✅ **Automatic Data Consolidation** - Merges data from First, EveryDrive, and regional reports  
✅ **Duplicate Detection** - Removes driver duplicates across data sources  
✅ **Multi-Region Support** - Handles OR, WA, NE, IL, AZ, Richmond, Northern-CA, Cross-Borders, AK, NB  
✅ **Profit Margin Calculation** - Automatic deduction tracking and % calculations  
✅ **Interactive Dashboard** - Real-time analytics with Streamlit  
✅ **Historical Database** - SQLite backend for trend analysis and comparisons  
✅ **Professional Reporting** - Excel workbooks with formatted sheets  
✅ **Weekly Automation** - Template-based data imports  

---

## 📦 Components

### 1. **Excel Management Workbook** 
**File:** `Beyond_Transportation_Weekly_Report.xlsx`

**7 Worksheets:**

| Sheet | Purpose |
|-------|---------|
| **Dashboard** | Company KPIs and high-level metrics |
| **Regional Summary** | Performance breakdown by region (profit, margin, trips) |
| **Driver Master** | Complete driver database with editable fields (Routing, Bank Account, SSN) |
| **Trip Details** | Itemized view of every trip record |
| **Profit Analysis** | Detailed margin metrics and profitability by region |
| **Data Import Template** | Template for uploading new weekly data |
| **Instructions** | User guide and system documentation |

**Key Metrics Tracked:**
- Gross Revenue (earnings from trips)
- Payments (amounts paid to drivers)
- Deductions (company profit/overhead)
- Profit Margin % (profitability ratio)
- Trips, Miles, Drivers per region

---

### 2. **Interactive Analytics Dashboard**
**File:** `transportation_dashboard.py`

**Launch Command:**
```bash
streamlit run transportation_dashboard.py
```

**Includes 6 Views:**

1. **📊 Executive Dashboard** - Company-wide KPIs, revenue distribution, profit by region
2. **📈 Regional Analysis** - Deep dive into each region's performance, top drivers, profitability
3. **👥 Driver Performance** - Driver rankings by revenue, profit, trips; productivity scatter plots
4. **🔍 Trip Details** - Filtered view of all trip records with advanced filtering
5. **📉 Comparative Analysis** - Regional comparisons, trend analysis, efficiency benchmarks
6. **💾 Data Management** - CSV export, system statistics, data import instructions

---

### 3. **Historical Database**
**File:** `beyond_transportation.db` (SQLite)

**Tables:**
- `weekly_summary` - Aggregate company metrics by week
- `regional_performance` - Regional breakdown by week
- `driver_performance` - Driver statistics by week
- `trip_details` - Individual trip records
- `driver_master` - Driver database (with Routing, Bank Account, SSN fields)
- `region_master` - Region database
- `trend_analysis` - Trend tracking

**Views:**
- `vw_weekly_trend` - Weekly trends over time
- `vw_region_trend` - Regional performance trends
- `vw_top_performers` - Driver rankings

---

### 4. **Python Analytics Module**
**File:** `analytics.py`

**Purpose:** Query the database programmatically for custom reports and integrations

**Key Methods:**
```python
from analytics import TransportationAnalytics

analytics = TransportationAnalytics()

# Get recent weeks
recent = analytics.get_weekly_summary(limit=10)

# Get top drivers
top_drivers = analytics.get_driver_ranking(limit=20)

# Compare weeks
comparison = analytics.get_week_comparison(weeks=4)

# Get region trend
region_trend = analytics.get_region_trend(region="Oregon-Washington")

# Get alerts
alerts = analytics.get_alerts()
```

---

## 🚀 Quick Start

### Step 1: View the Excel Report
1. Download `Beyond_Transportation_Weekly_Report.xlsx`
2. Open in Excel/Google Sheets
3. Review:
   - **Dashboard** for company overview
   - **Regional Summary** for region-by-region breakdown
   - **Driver Master** to add Routing, Bank Account, SSN info
   - **Profit Analysis** for detailed margin metrics

### Step 2: Launch the Interactive Dashboard
```bash
cd /workspace
streamlit run transportation_dashboard.py
```

Then open your browser to the displayed URL (typically `http://localhost:8501`)

### Step 3: Upload Weekly Data
1. Export new weekly reports from First/EveryDrive
2. Use the **Data Import Template** sheet in Excel
3. Run the consolidation script to refresh all data
4. All calculations update automatically

---

## 📊 Current Data Summary

**Week of June 8-12, 2026:**

| Metric | Value |
|--------|-------|
| **Total Drivers** | 123 |
| **Total Regions** | 7 |
| **Total Trips** | 677 |
| **Total Miles** | 18,802 |
| **Gross Revenue** | $57,247.00 |
| **Driver Payments** | $52,490.00 |
| **Total Profit** | $4,757.00 |
| **Overall Margin** | 8.3% |

**Regional Performance:**
- ✓ Oregon-Washington: $50,418 profit
- ✓ Nebraska: $1,274 profit
- ✓ Illinois: $243 profit
- ✓ Arizona: $285 profit
- ⚠️ Richmond: -$19,227 (review needed)
- ⚠️ Northern-California: -$28,676 (review needed)
- ✓ Cross-Borders: $440 profit

---

## 🔄 Weekly Update Workflow

### Every Monday:

**1. Collect Data (15 min)**
- Export from First reporting system
- Export from EveryDrive platform
- Get regional reports (OR, WA, NE, IL, AZ, Richmond, CA, Alaska, Nebraska)

**2. Prepare Data (10 min)**
- Use Data Import Template in Excel
- Paste weekly records
- Ensure driver names are consistent

**3. Run Consolidation (5 min)**
```bash
python3 consolidation_script.py --week "2026-06-23"
```

**4. Review Reports (10 min)**
- Open Excel workbook
- Check Dashboard for anomalies
- Review Regional Summary

**5. Analyze Trends (15 min)**
- Launch Streamlit dashboard
- Check comparative analysis
- Identify weak regions/drivers

**6. Archive & Share (5 min)**
- Save Excel as: `Weekly_Report_[DATE].xlsx`
- Export CSV from dashboard
- Share with stakeholders

---

## 📁 File Structure

```
/workspace/
├── Beyond_Transportation_Weekly_Report.xlsx    # Main Excel workbook
├── transportation_dashboard.py                  # Streamlit analytics app
├── analytics.py                                 # Python analytics module
├── beyond_transportation.db                     # SQLite database (historical)
├── consolidation_script.py                      # Weekly update automation
├── README.md                                    # This file
│
└── inputs/                                      # Raw data files (for reference)
    ├── OR-WA-Jun.-08-12-59eb.xlsx
    ├── NE-Report--June-16th-4dc7.xlsx
    ├── IL-Report--June-15th-5697.xlsx
    ├── ABQ-Payments-June-8th-to-June-12th-13bd.xlsx
    ├── RS-Jun-8---12-d838.xlsx
    ├── North-CA-08th---12th-June-2026-8dd3.xlsx
    └── [other regional reports]
```

---

## 🎯 Key Features Explained

### 1. Automatic Duplicate Removal
The system detects drivers appearing in multiple data sources and consolidates them into a single record. Example:
- "Abdo A Osman" in OR report + "Abdo Osman" in WA report → Single driver record

### 2. Profit Margin Calculation
For each trip/region/driver:
```
Gross Revenue = $100
Payment to Driver = $80
Deductions = $20 (company profit)
Profit Margin % = (20 / 100) × 100 = 20%
```

### 3. Multi-Source Revenue Tracking
Automatically combines revenue from:
- First (primary dispatch system)
- EveryDrive (alternative platform)
- Regional payment reports
- All deduplicated and consolidated

### 4. Historical Trend Analysis
Database automatically captures:
- Weekly trends in revenue and profit
- Regional performance changes
- Driver productivity over time
- Allows week-over-week comparisons

---

## 🔧 Customization

### Add Driver Information
1. Open Excel workbook
2. Go to **Driver Master** sheet
3. Fill in columns:
   - **Routing** (route/service area)
   - **Bank Account** (payment account)
   - **SSN** (social security number)
4. Save and system retains the data

### Add New Region
1. Update `regions` dictionary in consolidation script
2. Add file path for new region's report
3. Re-run consolidation
4. New region appears in all reports automatically

### Create Custom Report
Use the Python analytics module:
```python
from analytics import TransportationAnalytics

analytics = TransportationAnalytics()

# Custom query
df = analytics.get_region_performance(week_id=1)
df[df['profit'] > 1000].to_csv('high_profit_regions.csv')
```

---

## ⚠️ Alerts & Monitoring

The system automatically flags:
- **Low Margin Regions** - Margins below 5%
- **Negative Profit Drivers** - Drivers losing money
- **Data Anomalies** - Missing fields or inconsistencies
- **Weak Performers** - Drivers with low trip counts

View alerts in:
- Excel Dashboard sheet (color-coded)
- Streamlit app (Comparative Analysis)
- Database query: `analytics.get_alerts()`

---

## 🔐 Data Security

- **SQLite Database** - Local file-based, portable
- **Excel Files** - Password-optional (set as needed)
- **Backups** - Save weekly snapshots
- **Access Control** - Share files as needed with team

---

## 📞 Support & Maintenance

### Common Tasks

**Q: How do I add a new region?**
A: Add the region name and file path to the `regions` dictionary, then re-run the consolidation.

**Q: How do I fix a driver's profit calculation?**
A: The calculation is automatic (Gross - Payment). Edit the source data if the calculation is wrong.

**Q: Can I compare last week to this week?**
A: Yes! Use the Comparative Analysis sheet in the dashboard to see week-over-week trends.

**Q: How do I export data?**
A: Use the Data Management sheet in the dashboard to download CSV files of any data.

**Q: Where are duplicates removed?**
A: In the consolidation script, drivers with similar names (normalized) are merged automatically.

---

## 🎓 System Architecture

```
Raw Data Files (First, EveryDrive, Regional Reports)
         ↓
    Data Loader (Consolidation Script)
         ↓
   Deduplication Engine
         ↓
    Profit Calculation
         ↓
    ├─→ Excel Workbook (Reports)
    ├─→ SQLite Database (History)
    └─→ Python Module (Custom Queries)
         ↓
    Streamlit Dashboard (Interactive Analytics)
         ↓
    Reports, Exports, Alerts
```

---

## 📈 Best Practices

1. **Weekly Schedule** - Run consolidation every Monday morning
2. **Data Validation** - Review Dashboard alerts before sharing reports
3. **Archive Reports** - Save dated copies for audit trail
4. **Driver Updates** - Maintain Driver Master with current bank/routing info
5. **Trend Review** - Check Comparative Analysis for performance changes
6. **Alert Response** - Investigate low-margin regions within 24 hours

---

## 🚀 Next Steps

1. **Download** `Beyond_Transportation_Weekly_Report.xlsx` for current week
2. **Launch** `streamlit run transportation_dashboard.py` for interactive view
3. **Review** Regional Summary for performance insights
4. **Update** Driver Master sheet with Routing/Bank Account info
5. **Schedule** weekly consolidation runs on your calendar
6. **Share** reports with management team

---

## 📝 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-06-16 | Initial system build with 7 regions, 123 drivers, full analytics |

---

## 📧 System Owner

**Hatem** (Beyond Transportation)  
System built by: Raccoon AI  
Last Updated: June 16, 2026

---

**The system is now ready for weekly use. All data is consolidated, deduplicated, and ready for analysis.**
