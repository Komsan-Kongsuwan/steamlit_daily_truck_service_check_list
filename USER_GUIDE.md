# 📖 User Guide - Truck Daily Service Check List Dashboard

## Table of Contents
1. [Getting Started](#getting-started)
2. [Dashboard Overview](#dashboard-overview)
3. [Features Guide](#features-guide)
4. [Data Management](#data-management)
5. [Tips & Best Practices](#tips--best-practices)
6. [Troubleshooting](#troubleshooting)

---

## Getting Started

### First Time Setup

#### For Windows Users:
1. Double-click `start.bat`
2. Wait for installation to complete
3. Browser will open automatically

#### For Mac/Linux Users:
1. Open Terminal
2. Navigate to the dashboard folder
3. Run: `./start.sh`
4. Browser will open automatically

#### For Web Users (Streamlit Cloud):
1. Open the provided URL
2. No installation needed!

### Uploading Your Data

1. Look for the **sidebar** on the left
2. Find the **"Upload Checklist Excel File"** section
3. Click **"Browse files"**
4. Select your `TRNBP__Truck_daily_check_list.xlsx` file
5. Wait for the data to load (2-5 seconds)

✅ **Success!** The dashboard will now display your data

---

## Dashboard Overview

### Main Sections

#### 1. Overview Statistics (Top)
Four key metrics displayed in cards:
- **Total Inspections**: Number of inspections in selected period
- **Unique Trucks**: How many different trucks were inspected
- **Pass Rate**: Percentage of inspections that passed
- **Failed Inspections**: Number of inspections that need attention

#### 2. Visual Analytics (Middle)
Three interactive charts:
- **Pie Chart**: Shows Pass/Warning/Fail distribution
- **Bar Chart**: Issues grouped by truck type
- **Timeline Chart**: Inspection trends over time

#### 3. Detailed Records (Bottom)
- Searchable table with all inspection data
- Color-coded status indicators
- Click any row for more details

#### 4. Export Section (Bottom)
- Download filtered data
- Download summary reports

---

## Features Guide

### 🔍 Filtering Data

#### By Date Range
1. Find **"Select Date Range"** in sidebar
2. Click the calendar icon
3. Select start and end dates
4. Dashboard updates automatically

**Use Cases:**
- Weekly reports: Select last 7 days
- Monthly analysis: Select entire month
- Compare periods: Switch between date ranges

#### By Truck Number
1. Find **"Select Truck"** dropdown in sidebar
2. Choose specific truck or "All"
3. See data for just that truck

**Use Cases:**
- Track individual truck history
- Investigate recurring issues
- Compare truck performance

#### By Truck Type
1. Find **"Select Truck Type"** dropdown in sidebar
2. Choose type (4W, 6W, 10W, etc.)
3. Compare types side-by-side

**Use Cases:**
- Identify type-specific issues
- Maintenance planning by type
- Resource allocation

### 📊 Understanding Charts

#### Pie Chart (Inspection Status)
- **Green (Pass)**: No issues found ✅
- **Yellow (Warning)**: Minor issues ⚠️
- **Red (Fail)**: Critical issues ❌

**How to Read:**
- Hover over sections for exact counts
- Larger sections = more common status
- Click legend to show/hide categories

#### Bar Chart (Issues by Type)
- Groups inspections by truck type
- Shows status breakdown for each type
- Hover for detailed numbers

**What to Look For:**
- Which types have most failures?
- Are warnings concentrated in specific types?
- Compare maintenance needs

#### Timeline Chart (Trends)
- X-axis: Dates
- Y-axis: Number of inspections
- Lines show Pass/Warning/Fail trends

**What to Look For:**
- Upward trend in failures? (Need attention)
- Consistent pass rate? (Good maintenance)
- Spikes on specific dates? (Investigate)

### 📋 Detailed Records Table

#### Understanding Columns
- **Date**: When inspection was performed
- **ทะเบียนรถ (Truck No)**: License plate number
- **ประเภทรถ (Type)**: Truck classification
- **หมายเลขกิโลเมตร (Mileage)**: Odometer reading
- **Status**: Pass/Warning/Fail
- **Issues Count**: Number of problems found

#### Color Coding
| Status | Color | Meaning |
|--------|-------|---------|
| Pass | 🟢 Green | All checks normal |
| Warning | 🟡 Yellow | Minor issues detected |
| Fail | 🔴 Red | Critical issues found |

#### Sorting & Searching
- Click column headers to sort
- Use browser's Find (Ctrl+F) to search
- Scroll horizontally for more columns

### 🔎 Detailed Inspection View

#### How to Use
1. Scroll to **"Detailed Inspection View"** section
2. Use dropdown to select an inspection
3. View truck info and issues found

#### Information Displayed

**Left Panel (Truck Information):**
- Truck registration number
- Truck type/classification
- Current mileage
- Inspection date
- Overall status with icon

**Right Panel (Issues Found):**
- List of all detected issues
- Specific component affected
- Issue description
- Empty if no issues (✅)

**Use Cases:**
- Investigate failed inspections
- Prepare maintenance work orders
- Track issue history
- Document for reports

### 💾 Exporting Data

#### Option 1: Download Filtered Data
- Gets all records matching your filters
- CSV format (opens in Excel)
- Includes all columns
- Filename: `truck_inspection_data_YYYYMMDD.csv`

**When to Use:**
- Share data with team
- Further analysis in Excel
- Create custom reports
- Archive records

#### Option 2: Download Summary Report
- High-level statistics only
- Quick overview metrics
- Perfect for management
- Filename: `truck_inspection_summary_YYYYMMDD.csv`

**When to Use:**
- Daily/weekly reports
- Management presentations
- KPI tracking
- Trend analysis

---

## Data Management

### Understanding Status Classification

The dashboard automatically classifies each inspection:

#### ✅ Pass Status
Inspection passes when:
- All components show "ปกติ" (normal)
- All checks show "ผ่าน" (pass)
- No issues detected
- All equipment present and functional

#### ⚠️ Warning Status
Warning assigned when:
- Minor wear detected
- Low pressure (but not flat)
- Small cracks or damage
- Non-critical missing items
- Parts need attention soon

**Keywords that trigger Warning:**
- เสีย (broken, but minor)
- รอยแตก (cracks)
- รอยฉีก (tears)
- ลมอ่อน (low pressure)
- เสื่อมสภาพ (worn out)

#### ❌ Fail Status
Fails when critical issues found:
- Leaks (น้ำมันรั่ว, รั่วซึม)
- Structural damage (ชำรุด)
- Missing required equipment
- Safety violations
- Any "ไม่ผ่าน" result

**Keywords that trigger Fail:**
- ไม่ผ่าน (not pass)
- ชำรุด (damaged)
- รั่ว (leak)
- หลุด (loose/detached)
- ไม่มี (missing)

### Best Practices

#### Daily Usage
1. **Morning Review**
   - Upload latest data
   - Check yesterday's inspections
   - Identify any failures
   - Plan maintenance

2. **Throughout Day**
   - Monitor new inspections
   - Address warnings promptly
   - Track work orders
   - Update status

3. **End of Day**
   - Review completion rate
   - Export daily report
   - Plan next day
   - Archive data

#### Weekly Tasks
- Compare week-over-week trends
- Identify recurring issues
- Schedule preventive maintenance
- Review pass rates by truck type

#### Monthly Tasks
- Generate monthly reports
- Analyze failure patterns
- Update maintenance schedules
- Review with management

---

## Tips & Best Practices

### 📈 Maximizing Dashboard Value

#### 1. Regular Updates
- Upload data daily for accurate trends
- Don't let data go stale
- Set reminders for data updates

#### 2. Consistent Filtering
- Use same date ranges for comparisons
- Document your filter settings
- Save screenshots of key metrics

#### 3. Act on Insights
- **High failure rate?** → Review inspection process
- **Specific truck failing?** → Schedule maintenance
- **Type-specific issues?** → Update training
- **Increasing trends?** → Allocate resources

#### 4. Share Effectively
- Export reports for meetings
- Use screenshots in presentations
- Share dashboard URL with team
- Schedule regular review sessions

### 🎯 Common Use Cases

#### Use Case 1: Daily Operations
**Goal:** Monitor today's inspections
1. Set date to today only
2. Check pass rate
3. Review any failures immediately
4. Export summary for supervisor

#### Use Case 2: Truck Performance
**Goal:** Check specific truck's health
1. Filter by truck number
2. Look at timeline for trends
3. Check issue history
4. Plan maintenance if needed

#### Use Case 3: Fleet Analysis
**Goal:** Compare truck types
1. Don't filter by truck
2. Look at "Issues by Type" chart
3. Identify problematic types
4. Allocate maintenance resources

#### Use Case 4: Historical Review
**Goal:** Analyze past month
1. Set date range to last 30 days
2. Check overall pass rate
3. Export full data
4. Create management report

### ⚡ Performance Tips

#### For Large Datasets
- Filter by date range first
- Then apply truck filters
- Export data for heavy analysis
- Close unused browser tabs

#### For Slow Loading
- Check your internet connection
- Reduce file size if possible
- Clear browser cache
- Try different browser

---

## Troubleshooting

### Common Issues & Solutions

#### Problem: File Won't Upload
**Symptoms:** Error message after selecting file
**Solutions:**
1. Check file format is .xlsx (not .xls or .csv)
2. Verify file size < 200MB
3. Ensure file has 'DATA' sheet
4. Check file isn't corrupted
5. Close file in Excel if it's open

#### Problem: Data Not Displaying
**Symptoms:** Blank charts or tables
**Solutions:**
1. Check date filter range includes data
2. Verify 'Start time' column exists
3. Make sure filters aren't too restrictive
4. Try resetting filters to "All"
5. Refresh browser page

#### Problem: Charts Look Wrong
**Symptoms:** Unexpected visualizations
**Solutions:**
1. Verify data format in Excel
2. Check for missing values
3. Ensure dates are proper format
4. Look for duplicate entries
5. Re-upload the file

#### Problem: Export Not Working
**Symptoms:** Download doesn't start
**Solutions:**
1. Check browser's download settings
2. Allow pop-ups for the site
3. Check available disk space
4. Try different browser
5. Right-click and "Save As"

#### Problem: Slow Performance
**Symptoms:** Dashboard is laggy
**Solutions:**
1. Reduce date range
2. Filter by specific truck
3. Close other applications
4. Clear browser cache
5. Check internet speed

### Getting Help

#### Before Asking for Help
1. Try refreshing the page
2. Check this guide's troubleshooting section
3. Verify your data format
4. Note any error messages
5. Try with a smaller file

#### When Reporting Issues
Include:
- What you were trying to do
- What happened instead
- Any error messages
- Browser and version
- File size and format
- Screenshots if possible

---

## Keyboard Shortcuts

| Action | Windows/Linux | Mac |
|--------|---------------|-----|
| Find | Ctrl + F | Cmd + F |
| Refresh | Ctrl + R | Cmd + R |
| Download | Ctrl + S | Cmd + S |
| Zoom In | Ctrl + Plus | Cmd + Plus |
| Zoom Out | Ctrl + Minus | Cmd + Minus |

---

## FAQ

**Q: How often should I upload data?**
A: Daily for best insights. At minimum, weekly.

**Q: Can I edit the data in the dashboard?**
A: No, you must edit in Excel and re-upload.

**Q: How long is data retained?**
A: Data stays in the dashboard until you close/refresh. For permanent storage, use export feature.

**Q: Can multiple people use it at once?**
A: Yes! On Streamlit Cloud, each user has their own session.

**Q: What if I don't see my truck in the list?**
A: Make sure the truck number is in the uploaded Excel file.

**Q: How do I change the date format?**
A: Date format comes from your Excel file. Format dates there before uploading.

**Q: Can I print the dashboard?**
A: Use browser's print feature (Ctrl+P), or export to CSV and format in Excel.

**Q: Is my data secure?**
A: Data stays in your session only. Not stored on servers. Use secure networks.

---

## Appendix

### Dashboard Color Guide
- 🟢 **Green**: Good, passing, normal
- 🟡 **Yellow**: Warning, needs attention
- 🔴 **Red**: Failed, critical, urgent
- 🔵 **Blue**: Primary UI elements
- ⚫ **Gray**: Neutral, inactive

### File Requirements
- Format: Excel (.xlsx)
- Required Sheet: 'DATA'
- Optional Sheet: 'SUMMARY'
- Max Size: 200MB
- Encoding: UTF-8

### Data Columns Required
- Start time
- ทะเบียนรถ (Truck No)
- ประเภทรถ (Type)
- หมายเลขกิโลเมตรของรถ (Mileage)
- Various inspection checkpoints

---

**Need More Help?** Contact your IT administrator or refer to the technical README file.

**Version:** 1.0 | **Last Updated:** December 2025
