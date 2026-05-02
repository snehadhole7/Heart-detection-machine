# Streamlit Cloud Deployment Guide for HDDM

## What is Streamlit Cloud?
Streamlit Cloud is a free cloud hosting platform specifically designed for Streamlit apps. It automatically deploys your app when you push code to GitHub.

## Prerequisites
- GitHub account (https://github.com)
- Your HDDM repository on GitHub
- Streamlit account (free, created at streamlit.io/cloud)

## Step-by-Step Deployment

### Step 1: Prepare Your Repository for GitHub

1. **Initialize git** (if not already done):
```bash
cd "c:\Users\Vaibhav Dhole\Downloads\Heart  Detection  Machine"
git init
```

2. **Create .gitignore** (already done, but verify it excludes):
   - `.venv/` - Virtual environment
   - `__pycache__/` - Python cache
   - `data/raw/*` - Raw data files
   - `.env` - Environment variables
   - `models/*.pkl` - Trained models (optional - include these!)

3. **Configure git user** (first time only):
```bash
git config --global user.email "your_email@example.com"
git config --global user.name "Your Name"
```

4. **Create GitHub repository**:
   - Go to https://github.com/new
   - Name it: `HDDM` or `heart-disease-detection`
   - Choose Public (recommended)
   - Do NOT initialize with README (we have one)
   - Click "Create repository"

### Step 2: Push Code to GitHub

```bash
git add .
git commit -m "HDDM - Heart Disease Detection Machine - Initial Release"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/HDDM.git
git push -u origin main
```

### Step 3: Deploy to Streamlit Cloud

1. **Go to Streamlit Cloud Dashboard**:
   - Visit https://streamlit.io/cloud
   - Click "New app"
   - Sign in with GitHub

2. **Configure Your App**:
   - **Repository**: YOUR_USERNAME/HDDM
   - **Branch**: main
   - **Main file path**: app/app.py
   - **App URL**: Let Streamlit generate (e.g., hddm-detection.streamlit.app)

3. **Click "Deploy"**:
   - Streamlit automatically builds and deploys
   - App will be live in 1-3 minutes
   - View logs if any issues

### Step 4: Access Your Live App

Your HDDM website is now live at:
```
https://hddm-detection.streamlit.app
```
(Actual URL depends on your repository name)

## Sharing Your App

### URL to Share
```
Website: HDDM
Link: https://hddm-detection.streamlit.app
Created by: Sneha
```

### Social Media Post
```
🎉 HDDM - Heart Disease Detection Machine is now live! 🫀

Check out our AI-powered cardiac health analysis tool:
👉 https://hddm-detection.streamlit.app

Features:
✅ Advanced AI risk assessment
✅ Personalized diet plans
✅ Health tracking & monitoring
✅ Doctor reports

Powered by Sneha
```

## Custom Domain (Optional)

To use a custom domain like `hddm.com`:

1. **Purchase domain** from GoDaddy, Namecheap, etc.
2. **Update DNS records** to point to Streamlit Cloud
3. **Configure in Streamlit settings** (paid feature)

For now, the free Streamlit subdomain is perfect!

## Making Updates

After deployment, updates are automatic:

1. Make code changes locally
2. Commit and push to GitHub:
```bash
git add .
git commit -m "Update deployment with new features"
git push origin main
```
3. Streamlit automatically redeploys within seconds

## Troubleshooting

### App Won't Deploy
- **Check Requirements.txt**: All dependencies listed?
- **Check imports**: Are all modules available in requirements.txt?
- **Check main file**: Is main file path correct (app/app.py)?

### App Crashes After Deploy
- Check logs in Streamlit Cloud dashboard
- Look for import errors or missing dependencies
- Add missing packages to requirements.txt

### Slow Performance
- Clear cache in app settings
- Optimize data loading in code
- Consider caching expensive computations

## Updating from Local to Live

After making local changes:

```bash
# In your local project directory
git add .
git commit -m "Describe your changes"
git push origin main

# Your live app updates automatically!
```

## Support

- Streamlit Docs: https://docs.streamlit.io
- Community Forum: https://discuss.streamlit.io
- HDDM Creator: Sneha

---

**HDDM - Powered by Sneha**  
Making heart health detection accessible to everyone.
