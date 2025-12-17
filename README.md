# 🚛 Truck Daily Service Check List Dashboard

A comprehensive Streamlit dashboard for visualizing and analyzing truck daily service inspection data.

## Features

- **📊 Real-time Data Analysis**: Upload Excel files and get instant insights
- **🎯 Interactive Filtering**: Filter by date range, truck number, and truck type
- **📈 Visual Analytics**: 
  - Inspection status distribution (pie chart)
  - Issues by truck type (bar chart)
  - Timeline trends (line chart)
- **🔍 Detailed Views**: Drill down into specific inspections
- **💾 Export Functionality**: Download filtered data and summary reports
- **✅ Status Classification**: Automatic classification into Pass/Warning/Fail

## Installation

### Local Development

1. Install Python 3.8 or higher

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser to `http://localhost:8501`

## Deployment to Streamlit Cloud

### Step 1: Prepare Your Files

Ensure you have these files in your repository:
- `app.py` - Main application file
- `requirements.txt` - Python dependencies

### Step 2: Deploy to Streamlit Cloud

1. **Create a GitHub Repository**
   - Go to GitHub and create a new repository
   - Upload `app.py` and `requirements.txt` to the repository

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository and branch
   - Set the main file path to `app.py`
   - Click "Deploy"

3. **Wait for Deployment**
   - Streamlit Cloud will install dependencies and deploy your app
   - You'll get a unique URL like `https://your-app-name.streamlit.app`

### Step 3: Using the Dashboard

1. **Upload Data**
   - Use the sidebar file uploader
   - Select your `TRNBP__Truck_daily_check_list.xlsx` file

2. **Filter and Analyze**
   - Use date range selector
   - Filter by truck number or type
   - View statistics and charts

3. **Export Results**
   - Download filtered data as CSV
   - Download summary reports

## Dashboard Sections

### Overview Statistics
- Total inspections count
- Unique trucks monitored
- Pass rate percentage
- Failed inspections count

### Visual Analytics
- **Pie Chart**: Inspection status distribution (Pass/Warning/Fail)
- **Bar Chart**: Issues breakdown by truck type
- **Line Chart**: Inspection trends over time

### Detailed Records
- Sortable and filterable table of all inspections
- Color-coded status indicators
- Quick issue count view

### Inspection Details
- Select any inspection for detailed view
- See all truck information
- Review specific issues found

### Export Options
- Download filtered inspection data
- Download summary statistics report

## Status Classification

The dashboard automatically classifies inspections into three categories:

- **✅ Pass**: No issues found, all checks normal
- **⚠️ Warning**: Minor issues detected (worn parts, low pressure, etc.)
- **❌ Fail**: Critical issues found (leaks, damage, missing equipment)

## Data Format

The Excel file should contain:

**DATA Sheet**:
- Inspection records with truck details
- Check results for various components
- Timestamps and inspector information

**SUMMARY Sheet** (optional):
- Summary statistics
- Master truck list

## Customization

You can customize the dashboard by modifying `app.py`:

- Adjust status classification keywords
- Change color schemes
- Add new visualizations
- Modify export formats

## Troubleshooting

**Issue**: "File not loading"
- **Solution**: Ensure Excel file has 'DATA' sheet with correct structure

**Issue**: "Charts not displaying"
- **Solution**: Check if date columns are properly formatted

**Issue**: "Deployment fails"
- **Solution**: Verify all dependencies are in requirements.txt

## Support

For issues or questions:
1. Check the error message in the Streamlit interface
2. Verify your Excel file format matches the expected structure
3. Ensure all required columns are present

## Tech Stack

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive visualizations
- **OpenPyXL**: Excel file handling

## License

This project is provided as-is for truck fleet management and inspection tracking.

---

**Note**: Make sure to keep your inspection data secure and follow your organization's data handling policies.
