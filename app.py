import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import openpyxl
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="Truck Daily Service Check List",
    page_icon="🚛",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #2c3e50;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .status-pass {
        color: #28a745;
        font-weight: bold;
    }
    .status-fail {
        color: #dc3545;
        font-weight: bold;
    }
    .status-warning {
        color: #ffc107;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data(file):
    """Load data from Excel file"""
    if file is not None:
        try:
            # Read both sheets
            data_df = pd.read_excel(file, sheet_name='DATA')
            summary_df = pd.read_excel(file, sheet_name='SUMMARY')
            return data_df, summary_df
        except Exception as e:
            st.error(f"Error loading file: {str(e)}")
            return None, None
    return None, None

def clean_column_names(df):
    """Clean column names for easier access"""
    df.columns = df.columns.str.strip()
    return df

def analyze_inspection_status(row):
    """Analyze a single inspection row to determine pass/fail/warning status"""
    # Keywords that indicate issues
    fail_keywords = ['ไม่ผ่าน', 'ชำรุด', 'เสียหาย', 'รั่ว', 'หลุด', 'เสื่อมสภาพ', 'ผิดปกติ', 'ไม่มี']
    warning_keywords = ['เสีย', 'ตะปูทิ่ม', 'รอยแตก', 'รอยฉีก', 'ลมอ่อน']
    
    status_counts = {'pass': 0, 'fail': 0, 'warning': 0}
    issues = []
    
    # Check relevant columns (skip metadata columns)
    check_columns = row.index[10:]  # Start after basic info columns
    
    for col in check_columns:
        value = str(row[col]).lower() if pd.notna(row[col]) else ''
        
        if any(keyword in value for keyword in fail_keywords):
            status_counts['fail'] += 1
            issues.append(f"{col}: {row[col]}")
        elif any(keyword in value for keyword in warning_keywords):
            status_counts['warning'] += 1
            issues.append(f"{col}: {row[col]}")
        elif value and value not in ['nan', 'none', '']:
            if 'ปกติ' in value or 'ผ่าน' in value:
                status_counts['pass'] += 1
    
    # Determine overall status
    if status_counts['fail'] > 0:
        overall_status = 'Fail'
    elif status_counts['warning'] > 0:
        overall_status = 'Warning'
    else:
        overall_status = 'Pass'
    
    return overall_status, issues, status_counts

def main():
    # Header
    st.markdown('<div class="main-header">🚛 Truck Daily Service Check List Dashboard</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.image("https://via.placeholder.com/200x100/1f77b4/ffffff?text=TRNBP", use_container_width=True)
        st.markdown("### 📊 Dashboard Controls")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Upload Checklist Excel File",
            type=['xlsx'],
            help="Upload the TRNBP Truck daily check list.xlsx file"
        )
        
        st.markdown("---")
        st.markdown("### 📅 Filter Options")
    
    # Main content
    if uploaded_file is not None:
        data_df, summary_df = load_data(uploaded_file)
        
        if data_df is not None:
            data_df = clean_column_names(data_df)
            
            # Date filter
            if 'Start time' in data_df.columns:
                data_df['Date'] = pd.to_datetime(data_df['Start time']).dt.date
                
                with st.sidebar:
                    min_date = data_df['Date'].min()
                    max_date = data_df['Date'].max()
                    
                    date_range = st.date_input(
                        "Select Date Range",
                        value=(min_date, max_date),
                        min_value=min_date,
                        max_value=max_date
                    )
                    
                    if isinstance(date_range, tuple) and len(date_range) == 2:
                        start_date, end_date = date_range
                        filtered_df = data_df[(data_df['Date'] >= start_date) & (data_df['Date'] <= end_date)]
                    else:
                        filtered_df = data_df
                    
                    # Truck filter
                    if 'ทะเบียนรถ' in filtered_df.columns:
                        trucks = ['All'] + sorted(filtered_df['ทะเบียนรถ'].dropna().unique().tolist())
                        selected_truck = st.selectbox("Select Truck", trucks)
                        
                        if selected_truck != 'All':
                            filtered_df = filtered_df[filtered_df['ทะเบียนรถ'] == selected_truck]
                    
                    # Truck type filter
                    if 'ประเภทรถ' in filtered_df.columns:
                        truck_types = ['All'] + sorted(filtered_df['ประเภทรถ'].dropna().unique().tolist())
                        selected_type = st.selectbox("Select Truck Type", truck_types)
                        
                        if selected_type != 'All':
                            filtered_df = filtered_df[filtered_df['ประเภทรถ'] == selected_type]
            else:
                filtered_df = data_df
            
            # Dashboard Overview
            st.markdown('<div class="sub-header">📊 Overview Statistics</div>', unsafe_allow_html=True)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                total_inspections = len(filtered_df)
                st.metric(
                    label="Total Inspections",
                    value=total_inspections,
                    delta=None
                )
            
            with col2:
                unique_trucks = filtered_df['ทะเบียนรถ'].nunique() if 'ทะเบียนรถ' in filtered_df.columns else 0
                st.metric(
                    label="Unique Trucks",
                    value=unique_trucks,
                    delta=None
                )
            
            # Analyze inspection results
            inspection_results = []
            for idx, row in filtered_df.iterrows():
                status, issues, counts = analyze_inspection_status(row)
                inspection_results.append({
                    'status': status,
                    'issues_count': len(issues),
                    'fail_count': counts['fail'],
                    'warning_count': counts['warning']
                })
            
            results_df = pd.DataFrame(inspection_results)
            
            with col3:
                pass_count = (results_df['status'] == 'Pass').sum()
                pass_rate = (pass_count / len(results_df) * 100) if len(results_df) > 0 else 0
                st.metric(
                    label="Pass Rate",
                    value=f"{pass_rate:.1f}%",
                    delta=f"{pass_count} trucks"
                )
            
            with col4:
                fail_count = (results_df['status'] == 'Fail').sum()
                st.metric(
                    label="Failed Inspections",
                    value=fail_count,
                    delta="Need Attention" if fail_count > 0 else "Good",
                    delta_color="inverse"
                )
            
            st.markdown("---")
            
            # Visual Analytics
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown('<div class="sub-header">📈 Inspection Status Distribution</div>', unsafe_allow_html=True)
                
                status_counts = results_df['status'].value_counts()
                
                fig = go.Figure(data=[go.Pie(
                    labels=status_counts.index,
                    values=status_counts.values,
                    hole=.3,
                    marker_colors=['#28a745', '#ffc107', '#dc3545']
                )])
                
                fig.update_layout(
                    showlegend=True,
                    height=300,
                    margin=dict(l=20, r=20, t=30, b=20)
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown('<div class="sub-header">🔧 Issues by Truck Type</div>', unsafe_allow_html=True)
                
                if 'ประเภทรถ' in filtered_df.columns:
                    filtered_df['Status'] = results_df['status'].values
                    type_status = filtered_df.groupby(['ประเภทรถ', 'Status']).size().reset_index(name='Count')
                    
                    fig = px.bar(
                        type_status,
                        x='ประเภทรถ',
                        y='Count',
                        color='Status',
                        barmode='group',
                        color_discrete_map={'Pass': '#28a745', 'Warning': '#ffc107', 'Fail': '#dc3545'}
                    )
                    
                    fig.update_layout(
                        height=300,
                        margin=dict(l=20, r=20, t=30, b=20),
                        xaxis_title="Truck Type",
                        yaxis_title="Number of Inspections"
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
            
            # Timeline chart
            st.markdown('<div class="sub-header">📅 Inspection Timeline</div>', unsafe_allow_html=True)
            
            if 'Date' in filtered_df.columns:
                filtered_df['Status'] = results_df['status'].values
                timeline_data = filtered_df.groupby(['Date', 'Status']).size().reset_index(name='Count')
                
                fig = px.line(
                    timeline_data,
                    x='Date',
                    y='Count',
                    color='Status',
                    markers=True,
                    color_discrete_map={'Pass': '#28a745', 'Warning': '#ffc107', 'Fail': '#dc3545'}
                )
                
                fig.update_layout(
                    height=350,
                    xaxis_title="Date",
                    yaxis_title="Number of Inspections",
                    hovermode='x unified'
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("---")
            
            # Detailed Inspection Records
            st.markdown('<div class="sub-header">📋 Detailed Inspection Records</div>', unsafe_allow_html=True)
            
            # Add status to filtered dataframe
            filtered_df['Status'] = results_df['status'].values
            filtered_df['Issues Count'] = results_df['issues_count'].values
            
            # Display columns selection
            display_columns = ['Date', 'ทะเบียนรถ', 'ประเภทรถ', 'หมายเลขกิโลเมตรของรถ', 'Status', 'Issues Count']
            
            # Filter columns that exist in the dataframe
            display_columns = [col for col in display_columns if col in filtered_df.columns]
            
            # Create a styled dataframe
            def style_status(val):
                if val == 'Pass':
                    return 'background-color: #d4edda; color: #155724'
                elif val == 'Warning':
                    return 'background-color: #fff3cd; color: #856404'
                elif val == 'Fail':
                    return 'background-color: #f8d7da; color: #721c24'
                return ''
            
            styled_df = filtered_df[display_columns].style.applymap(
                style_status,
                subset=['Status']
            )
            
            st.dataframe(
                styled_df,
                use_container_width=True,
                height=400
            )
            
            # Detailed view for selected truck
            st.markdown('<div class="sub-header">🔍 Detailed Inspection View</div>', unsafe_allow_html=True)
            
            if len(filtered_df) > 0:
                selected_row = st.selectbox(
                    "Select inspection to view details",
                    options=range(len(filtered_df)),
                    format_func=lambda x: f"{filtered_df.iloc[x]['ทะเบียนรถ']} - {filtered_df.iloc[x]['Date']}" 
                        if 'ทะเบียนรถ' in filtered_df.columns else f"Row {x}"
                )
                
                if selected_row is not None:
                    row_data = filtered_df.iloc[selected_row]
                    status, issues, counts = analyze_inspection_status(row_data)
                    
                    col1, col2 = st.columns([1, 2])
                    
                    with col1:
                        st.markdown("##### Truck Information")
                        st.write(f"**Truck No:** {row_data.get('ทะเบียนรถ', 'N/A')}")
                        st.write(f"**Type:** {row_data.get('ประเภทรถ', 'N/A')}")
                        st.write(f"**Mileage:** {row_data.get('หมายเลขกิโลเมตรของรถ', 'N/A')}")
                        st.write(f"**Date:** {row_data.get('Date', 'N/A')}")
                        st.write(f"**Status:** {'✅ Pass' if status == 'Pass' else '⚠️ Warning' if status == 'Warning' else '❌ Fail'}")
                    
                    with col2:
                        st.markdown("##### Issues Found")
                        if issues:
                            for issue in issues:
                                st.warning(issue)
                        else:
                            st.success("No issues found! ✅")
            
            # Export functionality
            st.markdown("---")
            st.markdown('<div class="sub-header">💾 Export Data</div>', unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Export filtered data as CSV
                csv = filtered_df.to_csv(index=False).encode('utf-8-sig')
                st.download_button(
                    label="📥 Download Filtered Data (CSV)",
                    data=csv,
                    file_name=f"truck_inspection_data_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                )
            
            with col2:
                # Export summary report
                summary_data = {
                    'Total Inspections': [len(filtered_df)],
                    'Unique Trucks': [filtered_df['ทะเบียนรถ'].nunique() if 'ทะเบียนรถ' in filtered_df.columns else 0],
                    'Pass Count': [(results_df['status'] == 'Pass').sum()],
                    'Warning Count': [(results_df['status'] == 'Warning').sum()],
                    'Fail Count': [(results_df['status'] == 'Fail').sum()],
                    'Pass Rate (%)': [f"{(results_df['status'] == 'Pass').sum() / len(results_df) * 100:.1f}" if len(results_df) > 0 else 0]
                }
                summary_csv = pd.DataFrame(summary_data).to_csv(index=False).encode('utf-8-sig')
                
                st.download_button(
                    label="📥 Download Summary Report (CSV)",
                    data=summary_csv,
                    file_name=f"truck_inspection_summary_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                )
        
        else:
            st.error("Failed to load data from the Excel file.")
    
    else:
        # Welcome screen
        st.info("👆 Please upload the Truck Daily Check List Excel file using the sidebar to begin.")
        
        st.markdown("""
        ### 📋 About This Dashboard
        
        This dashboard provides comprehensive visualization and analysis of truck daily service inspections:
        
        - **Overview Statistics**: Quick summary of inspection metrics
        - **Visual Analytics**: Charts showing inspection status distribution and trends
        - **Timeline View**: Track inspection history over time
        - **Detailed Records**: Browse all inspection records with filtering
        - **Export Options**: Download filtered data and summary reports
        
        ### 🚀 Features
        
        - Real-time data analysis from uploaded Excel files
        - Interactive filtering by date, truck, and truck type
        - Status classification (Pass/Warning/Fail) based on inspection results
        - Visual charts and graphs for easy understanding
        - Detailed inspection view for troubleshooting
        - Export functionality for reporting
        
        ### 📁 File Requirements
        
        Upload an Excel file (.xlsx) with the following sheets:
        - **DATA**: Contains detailed inspection records
        - **SUMMARY**: Contains summary information (optional)
        """)

if __name__ == "__main__":
    main()
