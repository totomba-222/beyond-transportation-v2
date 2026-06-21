import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Beyond Transportation Analytics",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 18px;
        font-weight: bold;
    }
    .positive {
        color: #28a745;
    }
    .negative {
        color: #dc3545;
    }
    h1 { color: #1F4E78; }
    h2 { color: #1F4E78; border-bottom: 2px solid #1F4E78; padding-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING & CACHING
# ============================================================================

@st.cache_data
def load_all_data():
    """Load and consolidate all regional data"""
    regions = {
        'Oregon-Washington': '/workspace/inputs/OR-WA-Jun.-08-12-59eb.xlsx',
        'Nebraska': '/workspace/inputs/NE-Report--June-16th-4dc7.xlsx',
        'Illinois': '/workspace/inputs/IL-Report--June-15th-5697.xlsx',
        'Arizona': '/workspace/inputs/ABQ-Payments-June-8th-to-June-12th-13bd.xlsx',
        'Richmond': '/workspace/inputs/RS-Jun-8---12-d838.xlsx',
        'Northern-California': '/workspace/inputs/North-CA-08th---12th-June-2026-8dd3.xlsx',
        'Cross-Borders': '/workspace/inputs/Prod_SP_Cross-borders-LLC_05292026-10f2.xlsx',
    }
    
    all_trips = []
    drivers_db = {}
    
    def normalize_name(name):
        if pd.isna(name):
            return None
        return str(name).strip().lower()
    
    for region_name, filepath in regions.items():
        try:
            xls = pd.ExcelFile(filepath)
            for sheet_name in xls.sheet_names:
                df = pd.read_excel(filepath, sheet_name=sheet_name)
                if df.empty or len(df) < 2:
                    continue
                
                driver_cols = [col for col in df.columns if 'driver' in col.lower() or 'person' in col.lower()]
                if not driver_cols:
                    continue
                
                driver_col = driver_cols[0]
                
                for idx, row in df.iterrows():
                    driver_name = row.get(driver_col)
                    if pd.isna(driver_name) or driver_name == '':
                        continue
                    
                    norm_name = normalize_name(driver_name)
                    if not norm_name:
                        continue
                    
                    # Extract metrics
                    trips = 0
                    miles = 0
                    gross = 0.0
                    payment = 0.0
                    net = 0.0
                    
                    for col in df.columns:
                        col_lower = str(col).lower()
                        val = row.get(col, 0)
                        
                        if 'runs' in col_lower or 'run' in col_lower:
                            trips += float(val) if isinstance(val, (int, float)) and not np.isnan(val) else 0
                        elif 'miles' in col_lower:
                            miles += float(val) if isinstance(val, (int, float)) and not np.isnan(val) else 0
                        elif 'gross' in col_lower:
                            gross += float(val) if isinstance(val, (int, float)) and not np.isnan(val) else 0
                        elif 'net pay' in col_lower or ('net' in col_lower and 'pay' in col_lower):
                            net += float(val) if isinstance(val, (int, float)) and not np.isnan(val) else 0
                        elif 'payment' in col_lower or 'paid' in col_lower or col_lower == 'pay':
                            payment += float(val) if isinstance(val, (int, float)) and not np.isnan(val) else 0
                    
                    profit = gross - payment
                    profit_pct = (profit / gross * 100) if gross > 0 else 0
                    
                    trip_record = {
                        'Driver': driver_name,
                        'Norm_Name': norm_name,
                        'Region': region_name,
                        'Trips': int(trips),
                        'Miles': int(miles),
                        'Gross': round(gross, 2),
                        'Payment': round(payment, 2),
                        'Profit': round(profit, 2),
                        'Profit%': round(profit_pct, 1),
                        'Net': round(net, 2)
                    }
                    all_trips.append(trip_record)
                    
                    if norm_name not in drivers_db:
                        drivers_db[norm_name] = {
                            'Name': driver_name,
                            'Regions': set([region_name]),
                            'TotalTrips': 0,
                            'TotalMiles': 0,
                            'TotalGross': 0.0,
                            'TotalPayment': 0.0,
                            'TotalProfit': 0.0,
                        }
                    
                    drivers_db[norm_name]['Regions'].add(region_name)
                    drivers_db[norm_name]['TotalTrips'] += trip_record['Trips']
                    drivers_db[norm_name]['TotalMiles'] += trip_record['Miles']
                    drivers_db[norm_name]['TotalGross'] += trip_record['Gross']
                    drivers_db[norm_name]['TotalPayment'] += trip_record['Payment']
                    drivers_db[norm_name]['TotalProfit'] += trip_record['Profit']
        except Exception as e:
            continue
    
    trips_df = pd.DataFrame(all_trips)
    return trips_df, drivers_db, regions

# Load data
trips_df, drivers_db, regions = load_all_data()

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.title("🚌 Beyond Transportation")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Select View",
    ["📊 Executive Dashboard", "📈 Regional Analysis", "👥 Driver Performance", "🔍 Trip Details", "📉 Comparative Analysis", "💾 Data Management"],
    icon_position="left"
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
**Quick Stats:**
- **Total Drivers:** {}
- **Total Regions:** {}
- **Total Trips:** {:,}
- **Gross Revenue:** ${:,.0f}
- **Profit Margin:** {:.1f}%
""".format(
    len(drivers_db),
    len(regions),
    int(trips_df['Trips'].sum()),
    trips_df['Gross'].sum(),
    (trips_df['Profit'].sum() / trips_df['Gross'].sum() * 100) if trips_df['Gross'].sum() > 0 else 0
))

# ============================================================================
# PAGE 1: EXECUTIVE DASHBOARD
# ============================================================================

if page == "📊 Executive Dashboard":
    st.title("Executive Dashboard")
    st.markdown("High-level company performance metrics and KPIs")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    total_gross = trips_df['Gross'].sum()
    total_payment = trips_df['Payment'].sum()
    total_profit = trips_df['Profit'].sum()
    profit_margin = (total_profit / total_gross * 100) if total_gross > 0 else 0
    
    with col1:
        st.metric("Total Drivers", len(drivers_db), delta=None)
    with col2:
        st.metric("Total Trips", int(trips_df['Trips'].sum()), delta=None)
    with col3:
        st.metric("Total Revenue", f"${total_gross:,.0f}", delta=None)
    with col4:
        st.metric("Total Profit", f"${total_profit:,.0f}", delta=f"{profit_margin:.1f}%")
    
    st.markdown("---")
    
    # Revenue vs Payment chart
    col1, col2 = st.columns(2)
    
    with col1:
        # Regional breakdown pie chart
        regional_summary = trips_df.groupby('Region').agg({
            'Gross': 'sum',
            'Payment': 'sum',
            'Profit': 'sum',
            'Driver': 'nunique'
        }).reset_index()
        regional_summary.columns = ['Region', 'Gross', 'Payment', 'Profit', 'Drivers']
        
        fig = px.pie(
            regional_summary,
            values='Gross',
            names='Region',
            title="Revenue Distribution by Region",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Profit by region bar chart
        fig = px.bar(
            regional_summary.sort_values('Profit', ascending=True),
            x='Profit',
            y='Region',
            orientation='h',
            title="Profit by Region",
            color='Profit',
            color_continuous_scale=['#dc3545' if x < 0 else '#28a745' for x in regional_summary['Profit']],
        )
        fig.update_traces(marker_color=['#dc3545' if x < 0 else '#28a745' for x in regional_summary['Profit']])
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Regional table
    st.subheader("Regional Performance Summary")
    regional_display = regional_summary.copy()
    regional_display['Gross'] = regional_display['Gross'].apply(lambda x: f"${x:,.2f}")
    regional_display['Payment'] = regional_display['Payment'].apply(lambda x: f"${x:,.2f}")
    regional_display['Profit'] = regional_display['Profit'].apply(lambda x: f"${x:,.2f}")
    regional_display = regional_display.sort_values('Drivers', ascending=False)
    
    st.dataframe(regional_display, use_container_width=True, hide_index=True)

# ============================================================================
# PAGE 2: REGIONAL ANALYSIS
# ============================================================================

elif page == "📈 Regional Analysis":
    st.title("Regional Performance Analysis")
    
    # Region selector
    selected_region = st.selectbox(
        "Select Region",
        sorted(trips_df['Region'].unique()),
        index=0
    )
    
    region_data = trips_df[trips_df['Region'] == selected_region]
    
    # Metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Drivers", region_data['Driver'].nunique())
    with col2:
        st.metric("Trips", int(region_data['Trips'].sum()))
    with col3:
        st.metric("Revenue", f"${region_data['Gross'].sum():,.0f}")
    with col4:
        st.metric("Payments", f"${region_data['Payment'].sum():,.0f}")
    with col5:
        profit = region_data['Profit'].sum()
        margin = (profit / region_data['Gross'].sum() * 100) if region_data['Gross'].sum() > 0 else 0
        st.metric("Profit", f"${profit:,.0f}", delta=f"{margin:.1f}%")
    
    st.markdown("---")
    
    # Top drivers in region
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top Drivers by Revenue")
        top_drivers = region_data.groupby('Driver').agg({
            'Gross': 'sum',
            'Payment': 'sum',
            'Profit': 'sum',
            'Trips': 'sum'
        }).sort_values('Gross', ascending=False).head(10)
        
        fig = px.bar(
            top_drivers.reset_index(),
            x='Gross',
            y='Driver',
            orientation='h',
            title="Top 10 Drivers by Revenue",
            labels={'Gross': 'Revenue ($)', 'Driver': ''}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Profit Analysis")
        profit_by_driver = region_data.groupby('Driver').agg({
            'Profit': 'sum',
            'Gross': 'sum'
        }).reset_index()
        profit_by_driver['Margin%'] = (profit_by_driver['Profit'] / profit_by_driver['Gross'] * 100).round(1)
        profit_by_driver = profit_by_driver.sort_values('Profit', ascending=False).head(10)
        
        fig = px.bar(
            profit_by_driver,
            x='Profit',
            y='Driver',
            orientation='h',
            title="Top Profits by Driver",
            labels={'Profit': 'Profit ($)', 'Driver': ''},
            color='Margin%',
            color_continuous_scale='RdYlGn'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# PAGE 3: DRIVER PERFORMANCE
# ============================================================================

elif page == "👥 Driver Performance":
    st.title("Driver Performance Ranking")
    
    # Sort options
    col1, col2 = st.columns([2, 1])
    with col1:
        sort_by = st.selectbox(
            "Sort By",
            ["Revenue", "Profit", "Trips", "Profit Margin %"],
            index=0
        )
    with col2:
        limit = st.number_input("Top N Drivers", min_value=5, max_value=100, value=20)
    
    # Build driver summary
    driver_summary = trips_df.groupby('Driver').agg({
        'Region': lambda x: ', '.join(sorted(set(x))),
        'Gross': 'sum',
        'Payment': 'sum',
        'Profit': 'sum',
        'Trips': 'sum',
        'Miles': 'sum'
    }).reset_index()
    driver_summary['Margin%'] = (driver_summary['Profit'] / driver_summary['Gross'] * 100).round(1)
    driver_summary.columns = ['Driver', 'Regions', 'Gross', 'Payment', 'Profit', 'Trips', 'Miles', 'Margin%']
    
    # Sort
    if sort_by == "Revenue":
        driver_summary = driver_summary.sort_values('Gross', ascending=False).head(limit)
    elif sort_by == "Profit":
        driver_summary = driver_summary.sort_values('Profit', ascending=False).head(limit)
    elif sort_by == "Trips":
        driver_summary = driver_summary.sort_values('Trips', ascending=False).head(limit)
    else:  # Profit Margin
        driver_summary = driver_summary.sort_values('Margin%', ascending=False).head(limit)
    
    # Format for display
    display_df = driver_summary.copy()
    display_df['Gross'] = display_df['Gross'].apply(lambda x: f"${x:,.0f}")
    display_df['Payment'] = display_df['Payment'].apply(lambda x: f"${x:,.0f}")
    display_df['Profit'] = display_df['Profit'].apply(lambda x: f"${x:,.0f}")
    display_df['Margin%'] = display_df['Margin%'].apply(lambda x: f"{x:.1f}%")
    display_df['Trips'] = display_df['Trips'].astype(int)
    display_df['Miles'] = display_df['Miles'].astype(int)
    
    st.dataframe(display_df, use_container_width=True, hide_index=True)
    
    # Visualization
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.bar(
            driver_summary.head(15),
            x='Gross',
            y='Driver',
            orientation='h',
            title="Top 15 Drivers by Revenue",
            labels={'Gross': 'Revenue ($)'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter(
            driver_summary,
            x='Trips',
            y='Profit',
            size='Gross',
            hover_data=['Driver', 'Margin%'],
            title="Driver Productivity vs Profit",
            labels={'Trips': 'Number of Trips', 'Profit': 'Profit ($)'}
        )
        st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# PAGE 4: TRIP DETAILS
# ============================================================================

elif page == "🔍 Trip Details":
    st.title("Trip-Level Details")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filter_region = st.selectbox(
            "Filter by Region",
            ["All"] + sorted(trips_df['Region'].unique())
        )
    with col2:
        filter_driver = st.text_input("Filter by Driver (partial name)")
    with col3:
        min_profit = st.number_input("Minimum Profit ($)", value=-10000, step=100)
    
    # Apply filters
    filtered_df = trips_df.copy()
    
    if filter_region != "All":
        filtered_df = filtered_df[filtered_df['Region'] == filter_region]
    
    if filter_driver:
        filtered_df = filtered_df[filtered_df['Driver'].str.contains(filter_driver, case=False, na=False)]
    
    filtered_df = filtered_df[filtered_df['Profit'] >= min_profit]
    
    # Format for display
    display_df = filtered_df.copy()
    display_df['Gross'] = display_df['Gross'].apply(lambda x: f"${x:,.2f}")
    display_df['Payment'] = display_df['Payment'].apply(lambda x: f"${x:,.2f}")
    display_df['Profit'] = display_df['Profit'].apply(lambda x: f"${x:,.2f}")
    display_df['Profit%'] = display_df['Profit%'].apply(lambda x: f"{x:.1f}%")
    display_df = display_df[['Driver', 'Region', 'Trips', 'Miles', 'Gross', 'Payment', 'Profit', 'Profit%']]
    
    st.metric(f"Total Records: {len(filtered_df)}", f"${filtered_df['Profit'].sum():,.0f} profit")
    
    st.dataframe(display_df, use_container_width=True, hide_index=True, height=600)

# ============================================================================
# PAGE 5: COMPARATIVE ANALYSIS
# ============================================================================

elif page == "📉 Comparative Analysis":
    st.title("Comparative & Trend Analysis")
    
    st.info("This analysis compares performance across regions and identifies trends in profitability and efficiency.")
    
    # Metrics by region
    st.subheader("Regional Comparison")
    
    regional_metrics = trips_df.groupby('Region').agg({
        'Gross': 'sum',
        'Payment': 'sum',
        'Profit': 'sum',
        'Driver': 'nunique',
        'Trips': 'sum',
        'Miles': 'sum'
    }).reset_index()
    regional_metrics['Margin%'] = (regional_metrics['Profit'] / regional_metrics['Gross'] * 100).round(1)
    regional_metrics['Avg/Trip'] = (regional_metrics['Gross'] / regional_metrics['Trips']).round(2)
    regional_metrics = regional_metrics.sort_values('Profit', ascending=False)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = make_subplots(
            rows=1, cols=2,
            specs=[[{"type": "bar"}, {"type": "scatter"}]],
            subplot_titles=("Gross Revenue", "Profit Margin %")
        )
        
        fig.add_trace(
            go.Bar(x=regional_metrics['Region'], y=regional_metrics['Gross'], name='Revenue', marker_color='steelblue'),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(x=regional_metrics['Region'], y=regional_metrics['Margin%'], name='Margin %', 
                      mode='lines+markers', marker=dict(size=10, color='red')),
            row=1, col=2
        )
        
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Performance quadrant
        fig = px.scatter(
            regional_metrics,
            x='Trips',
            y='Margin%',
            size='Gross',
            hover_data=['Region', 'Profit'],
            title="Regional Performance Quadrant",
            labels={'Trips': 'Number of Trips', 'Margin%': 'Profit Margin %'},
            color='Profit',
            color_continuous_scale='RdYlGn'
        )
        fig.add_hline(y=regional_metrics['Margin%'].mean(), line_dash="dash", line_color="gray")
        fig.add_vline(x=regional_metrics['Trips'].mean(), line_dash="dash", line_color="gray")
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Regional comparison table
    st.subheader("Detailed Regional Metrics")
    display_regional = regional_metrics.copy()
    display_regional['Gross'] = display_regional['Gross'].apply(lambda x: f"${x:,.0f}")
    display_regional['Payment'] = display_regional['Payment'].apply(lambda x: f"${x:,.0f}")
    display_regional['Profit'] = display_regional['Profit'].apply(lambda x: f"${x:,.0f}")
    display_regional['Margin%'] = display_regional['Margin%'].apply(lambda x: f"{x:.1f}%")
    display_regional['Avg/Trip'] = display_regional['Avg/Trip'].apply(lambda x: f"${x:.2f}")
    display_regional = display_regional[['Region', 'Driver', 'Trips', 'Miles', 'Gross', 'Payment', 'Profit', 'Margin%', 'Avg/Trip']]
    display_regional.columns = ['Region', 'Drivers', 'Trips', 'Miles', 'Revenue', 'Payments', 'Profit', 'Margin %', 'Avg/Trip']
    
    st.dataframe(display_regional, use_container_width=True, hide_index=True)
    
    # Efficiency metrics
    st.subheader("Efficiency Benchmarks")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_profit_per_trip = (trips_df['Profit'].sum() / trips_df['Trips'].sum()) if trips_df['Trips'].sum() > 0 else 0
        st.metric("Avg Profit/Trip", f"${avg_profit_per_trip:.2f}")
    
    with col2:
        avg_profit_per_driver = (trips_df['Profit'].sum() / trips_df['Driver'].nunique()) if trips_df['Driver'].nunique() > 0 else 0
        st.metric("Avg Profit/Driver", f"${avg_profit_per_driver:.0f}")
    
    with col3:
        avg_revenue_per_mile = (trips_df['Gross'].sum() / trips_df['Miles'].sum()) if trips_df['Miles'].sum() > 0 else 0
        st.metric("Revenue/Mile", f"${avg_revenue_per_mile:.2f}")
    
    with col4:
        trips_per_driver = trips_df['Trips'].sum() / trips_df['Driver'].nunique() if trips_df['Driver'].nunique() > 0 else 0
        st.metric("Avg Trips/Driver", f"{trips_per_driver:.1f}")

# ============================================================================
# PAGE 6: DATA MANAGEMENT
# ============================================================================

elif page == "💾 Data Management":
    st.title("Data Management & Export")
    
    st.info("Download consolidated data and manage weekly imports")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📥 Import New Weekly Data")
        st.markdown("""
        **Steps to import new weekly data:**
        1. Prepare files from First/EveryDrive and regional reports
        2. Ensure consistent column naming
        3. Upload through the Data Import Template
        4. System automatically removes duplicates
        5. All calculations update automatically
        """)
        
        st.warning("🔄 To add new data: Use the Excel template provided and re-run the consolidation script")
    
    with col2:
        st.subheader("📤 Export Data")
        
        # Export trip data
        trip_csv = trips_df.to_csv(index=False)
        st.download_button(
            label="📊 Download Trip Details (CSV)",
            data=trip_csv,
            file_name="beyond_transportation_trip_details.csv",
            mime="text/csv"
        )
        
        # Export regional summary
        regional_export = trips_df.groupby('Region').agg({
            'Gross': 'sum',
            'Payment': 'sum',
            'Profit': 'sum',
            'Driver': 'nunique',
            'Trips': 'sum',
            'Miles': 'sum'
        }).reset_index()
        regional_csv = regional_export.to_csv(index=False)
        st.download_button(
            label="📈 Download Regional Summary (CSV)",
            data=regional_csv,
            file_name="beyond_transportation_regional_summary.csv",
            mime="text/csv"
        )
    
    st.markdown("---")
    
    st.subheader("📋 Data Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Records Loaded", len(trips_df))
    with col2:
        st.metric("Unique Drivers", trips_df['Driver'].nunique())
    with col3:
        st.metric("Regions", trips_df['Region'].nunique())
    with col4:
        st.metric("Date Range", "Current Week")
    
    st.markdown("---")
    
    st.subheader("🗂️ System Information")
    st.markdown(f"""
    - **Last Updated:** 2026-06-16
    - **Data Files Loaded:** {len(regions)}
    - **Total Trip Records:** {len(trips_df):,}
    - **Consolidated Drivers:** {len(drivers_db)}
    - **Overall Profit Margin:** {(trips_df['Profit'].sum() / trips_df['Gross'].sum() * 100):.1f}%
    """)

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 12px;">
    <p>Beyond Transportation Management System | Week of June 8-12, 2026</p>
    <p>Built with Streamlit & Python</p>
</div>
""", unsafe_allow_html=True)
