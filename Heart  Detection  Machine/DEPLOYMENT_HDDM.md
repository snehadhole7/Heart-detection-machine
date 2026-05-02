# HDDM - Heart Disease Detection Machine
## Streamlit Cloud Deployment Guide

### About HDDM
HDDM is a professional AI-powered heart disease detection system developed by Sneha. It provides instant cardiac risk assessment, personalized diet plans, and comprehensive health tracking.

### Quick Deployment to Streamlit Cloud (FREE)

#### Step 1: Prepare Your Repository
1. Create a GitHub account (https://github.com)
2. Create a new repository named `HDDM` or `heart-disease-detection`
3. Push your code:
```bash
git init
git add .
git commit -m "HDDM - Heart Disease Detection Machine"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/HDDM.git
git push -u origin main
```

#### Step 2: Deploy to Streamlit Cloud
1. Go to https://streamlit.io/cloud
2. Click "New app"
3. Select your GitHub repository
4. Choose branch: `main`
5. Set main file path: `app/app.py`
6. Click "Deploy"

#### Step 3: Your Deployed URL
Your app will be live at:
```
https://hddm-detection.streamlit.app
```
(Streamlit will auto-generate a URL based on your repo name)

### Custom Domain (Optional)
To use a custom domain (e.g., hddm-detection.com):
1. Purchase a domain from GoDaddy, Namecheap, or similar
2. Update DNS records to point to Streamlit Cloud
3. Add custom domain in Streamlit Cloud dashboard

### Deployment Requirements

**Required Files:**
- `requirements.txt` - All Python dependencies
- `app/app.py` - Main application
- `.streamlit/config.toml` - Streamlit configuration
- `src/` - All source code modules

**Recommended Files:**
- `runtime.txt` - Python version specification
- `.gitignore` - Exclude unnecessary files

### Environment Variables
If using API keys or secrets:
1. Go to app settings in Streamlit Cloud
2. Add secrets
3. Access in code: `st.secrets["key_name"]`

### After Deployment

**Share Your App:**
```
Website Name: HDDM
URL: https://hddm-detection.streamlit.app
Powered by Sneha
```

**Update README:**
Include: "Try HDDM: https://hddm-detection.streamlit.app"

### Features Available at HDDM
- Heart Disease Risk Assessment with AI
- Personalized Diet Plans (3 risk levels)
- Health Metrics Tracking
- Symptom Checker
- Doctor Consultation Reports
- Health Trend Analysis

### Troubleshooting

**If deployment fails:**
1. Check `requirements.txt` has all dependencies
2. Verify `app/app.py` has no import errors
3. Check logs in Streamlit Cloud dashboard
4. Ensure all file paths are relative, not absolute

**For questions:**
- Streamlit Community: https://discuss.streamlit.io
- Documentation: https://docs.streamlit.io

---

**Powered by Sneha**
HDDM - Bringing AI-Powered Health Detection to Everyone
