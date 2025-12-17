# 🚀 Streamlit Cloud Deployment Guide

## Quick Start - Deploy in 5 Minutes!

### Option 1: Deploy via GitHub (Recommended)

#### Step 1: Create GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click "New Repository" (green button)
3. Name it: `truck-inspection-dashboard`
4. Select "Public" (required for free Streamlit Cloud)
5. Click "Create repository"

#### Step 2: Upload Your Files

Upload these files to your GitHub repository:
- `app.py`
- `requirements.txt`
- `README.md`
- `.streamlit/config.toml`

**Method A: Via GitHub Web Interface**
1. Click "Add file" → "Upload files"
2. Drag and drop all files
3. Click "Commit changes"

**Method B: Via Git Command Line**
```bash
git init
git add .
git commit -m "Initial commit - Truck Inspection Dashboard"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/truck-inspection-dashboard.git
git push -u origin main
```

#### Step 3: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "Sign in with GitHub"
3. Click "New app"
4. Fill in the form:
   - **Repository**: Select `truck-inspection-dashboard`
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. Click "Deploy!"

#### Step 4: Wait for Deployment (2-3 minutes)

Streamlit will:
- Install Python packages
- Set up the environment
- Start your app

You'll see:
```
Installing dependencies...
✓ Dependencies installed
Starting app...
✓ App is live!
```

#### Step 5: Access Your Dashboard

Your app will be live at:
```
https://truck-inspection-dashboard-[your-username].streamlit.app
```

Share this URL with your team!

---

## Advanced Configuration

### Custom Domain (Optional)

1. Go to your app settings
2. Click "General"
3. Enter your custom domain
4. Follow DNS configuration instructions

### Environment Variables (If Needed)

1. Click "Settings" in your deployed app
2. Go to "Secrets"
3. Add any sensitive configuration in TOML format

### Update Your App

**Method 1: Push to GitHub**
```bash
# Make changes to app.py
git add .
git commit -m "Update dashboard features"
git push
```

Streamlit Cloud will automatically redeploy!

**Method 2: Reboot from Dashboard**
1. Go to your app's management page
2. Click "☰" menu
3. Click "Reboot app"

---

## Alternative Deployment Options

### Option 2: Deploy via Streamlit Cloud CLI

```bash
# Install Streamlit
pip install streamlit

# Login
streamlit cloud login

# Deploy
streamlit cloud deploy app.py
```

### Option 3: Local Network Deployment

For internal company use:

```bash
# Install dependencies
pip install -r requirements.txt

# Run on specific port
streamlit run app.py --server.port 8501

# Run on specific address (accessible to network)
streamlit run app.py --server.address 0.0.0.0
```

Access at: `http://YOUR_IP_ADDRESS:8501`

---

## Troubleshooting

### Issue: "Module not found" Error

**Solution**: 
```bash
# Check requirements.txt has all dependencies
cat requirements.txt

# Should show:
# streamlit==1.29.0
# pandas==2.1.4
# openpyxl==3.1.2
# plotly==5.18.0
```

### Issue: "App is sleeping"

**Cause**: Free tier apps sleep after inactivity
**Solution**: Click "Wake up" or upgrade to paid tier

### Issue: "Repository not found"

**Solution**: Make sure repository is Public, not Private

### Issue: "File upload not working"

**Solution**: 
- Check file size < 200MB
- Verify Excel file format (.xlsx)
- Ensure 'DATA' sheet exists

### Issue: "Slow performance"

**Solutions**:
- Reduce data processing in loops
- Use `@st.cache_data` decorator (already implemented)
- Consider data sampling for large datasets

---

## Performance Optimization Tips

### 1. Cache Data Loading
```python
@st.cache_data
def load_data(file):
    # Already implemented in app.py
    pass
```

### 2. Lazy Loading
- Load only necessary columns
- Filter data before processing
- Use pagination for large datasets

### 3. Efficient Updates
- Use `st.experimental_rerun()` sparingly
- Minimize widget callbacks
- Optimize Plotly charts

---

## Security Best Practices

### 1. Data Privacy
- Don't commit sensitive data to GitHub
- Use Streamlit Secrets for credentials
- Add `.gitignore` for data files:

```gitignore
*.xlsx
*.csv
*.xls
data/
__pycache__/
.env
```

### 2. Access Control
- Use Streamlit Cloud's built-in authentication (paid tier)
- Or implement custom login:
```python
import streamlit as st

def check_password():
    def password_entered():
        if st.session_state["password"] == "your_password":
            st.session_state["password_correct"] = True
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.text_input("Password", type="password", 
                     on_change=password_entered, key="password")
        return False
    elif not st.session_state["password_correct"]:
        st.text_input("Password", type="password", 
                     on_change=password_entered, key="password")
        st.error("😕 Password incorrect")
        return False
    else:
        return True

if check_password():
    # Your app code here
    pass
```

---

## Monitoring & Analytics

### View App Statistics

1. Go to your app's dashboard
2. Click "Analytics"
3. See:
   - Page views
   - Active users
   - Error rates
   - Performance metrics

### Set Up Alerts

1. Click "Settings"
2. Go to "Notifications"
3. Enable email alerts for:
   - App crashes
   - High error rates
   - Resource limits

---

## Upgrading Your Plan

### Free Tier Limits
- 1 GB RAM
- 1 CPU core
- Apps sleep after inactivity
- 3 active apps max

### Paid Tier Benefits ($20/month per user)
- More resources
- Always-on apps
- Priority support
- Custom authentication
- More concurrent apps

To upgrade:
1. Go to [share.streamlit.io/settings](https://share.streamlit.io/settings)
2. Click "Upgrade"
3. Choose plan
4. Enter payment info

---

## Getting Help

### Resources
- [Streamlit Documentation](https://docs.streamlit.io)
- [Streamlit Forum](https://discuss.streamlit.io)
- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-community-cloud)

### Support
- Free tier: Community forum
- Paid tier: Email support
- Enterprise: Dedicated support

---

## Maintenance Checklist

### Weekly
- [ ] Check app performance
- [ ] Review error logs
- [ ] Update data as needed

### Monthly
- [ ] Update dependencies
- [ ] Review user feedback
- [ ] Optimize slow queries
- [ ] Check storage usage

### Quarterly
- [ ] Update Streamlit version
- [ ] Security audit
- [ ] Feature updates
- [ ] Documentation review

---

## Next Steps

After deployment, consider:

1. **Add Authentication** - Protect sensitive data
2. **Set Up Backups** - Regular data exports
3. **Monitor Usage** - Track who's using the dashboard
4. **Gather Feedback** - Improve based on user needs
5. **Add Features** - Predictive maintenance, alerts, etc.

---

## Success! 🎉

Your Truck Inspection Dashboard is now live and accessible to your team!

**Share your app URL:**
```
https://truck-inspection-dashboard-[your-username].streamlit.app
```

**Quick Access QR Code:**
Generate at: https://www.qr-code-generator.com
Enter your app URL and share the QR code with your team!

---

**Questions?** Open an issue on GitHub or check the Streamlit Forum!
