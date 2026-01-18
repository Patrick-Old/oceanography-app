# Render Deployment Guide

## ✅ Pre-Deployment Security Checklist

Your app is **SAFE to deploy publicly**. Here's what I've verified:

### Security Review:
- ✅ No database credentials
- ✅ No API keys or tokens
- ✅ No user authentication (nothing to hack)
- ✅ No user data collection
- ✅ No file uploads
- ✅ Read-only application
- ✅ Sample data only (no real sensitive data)
- ✅ Flask SECRET_KEY uses environment variable
- ✅ No hardcoded passwords

### What This App Does:
- Serves static visualizations of oceanographic data
- Runs calculations on sample data
- Educational/research tool
- Based on published scientific paper

**Verdict: 100% safe to deploy publicly** 🟢

---

## 🔧 Environment Variables for Render

### Required (Optional but Recommended):

**1. SECRET_KEY** (for Flask sessions)
```
Variable: SECRET_KEY
Value: [Generate random string]
```

To generate a secure key, run locally:
```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### Optional:

**2. PYTHON_VERSION** (if Render doesn't detect it)
```
Variable: PYTHON_VERSION
Value: 3.9.18
```

**3. DEBUG** (keep False for production)
```
Variable: DEBUG
Value: False
```

---

## 📋 Step-by-Step Render Deployment

### Step 1: Push to GitHub

```bash
cd /Users/patrickold/Documents/Projects/oceanography-app

# Initialize git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "Oceanography Flask app - ready for deployment"

# Create repo on GitHub.com first, then:
git remote add origin https://github.com/YOUR_USERNAME/oceanography-app.git
git branch -M main
git push -u origin main
```

### Step 2: Create Render Account

1. Go to [render.com](https://render.com)
2. Click **"Get Started"** or **"Sign Up"**
3. Sign up with GitHub (recommended) or email

### Step 3: Deploy Web Service

1. **Dashboard** → Click **"New +"** → Select **"Web Service"**

2. **Connect Repository:**
   - Click "Connect account" to link GitHub
   - Find and select your `oceanography-app` repository
   - Click "Connect"

3. **Configure Service:**
   ```
   Name: oceanography-app (or your choice)
   Region: Oregon (US West) or closest to you
   Branch: main
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app
   Plan: Free
   ```

4. **Advanced Settings** (click to expand):

   **Environment Variables:**
   - Click "Add Environment Variable"
   - Key: `SECRET_KEY`
   - Value: `<paste your generated key>`

   **Auto-Deploy:**
   - ✅ Keep "Auto-Deploy" enabled (deploys on git push)

5. **Create Web Service:**
   - Click the blue "Create Web Service" button
   - Wait 2-5 minutes for initial deploy

### Step 4: Monitor Deployment

You'll see build logs in real-time:
```
==> Installing dependencies from requirements.txt
==> Build successful!
==> Starting service with gunicorn app:app
==> Your service is live!
```

### Step 5: Access Your App

Your app will be live at:
```
https://oceanography-app.onrender.com
```
(or whatever name you chose)

---

## 🎯 Post-Deployment Checklist

After deployment, test these URLs:

```bash
# Home page
https://your-app.onrender.com/

# Stratification page
https://your-app.onrender.com/stratification

# API endpoints
https://your-app.onrender.com/api/stratification/subarctic
https://your-app.onrender.com/api/models/WOA

# PWP Simulator
https://your-app.onrender.com/pwp-simulator
```

---

## ⚙️ Render Configuration Files (Already Created)

These files tell Render how to deploy:

**`requirements.txt`** - Python dependencies
```txt
Flask==3.0.0
numpy==1.24.3
matplotlib==3.7.2
pandas==2.0.3
seawater==3.3.4
plotly==5.17.0
scipy==1.11.3
gunicorn==21.2.0
python-dotenv==1.0.0
```

**`runtime.txt`** - Python version
```txt
python-3.9.18
```

**`Procfile`** - Start command
```txt
web: gunicorn app:app
```

**`render.yaml`** - Render configuration (optional, auto-detected)
```yaml
services:
  - type: web
    name: oceanography-app
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "gunicorn app:app"
```

---

## 🔄 Making Updates After Deployment

### Method 1: Git Push (Automatic)

Render auto-deploys when you push to GitHub:

```bash
# Make changes to your code
git add .
git commit -m "Updated visualization colors"
git push origin main
# Render automatically rebuilds and deploys!
```

### Method 2: Manual Deploy

In Render dashboard:
1. Go to your service
2. Click "Manual Deploy" → "Deploy latest commit"

---

## 🐛 Troubleshooting

### Issue: "Build failed - seawater not found"

**Solution:** Ensure Python 3.9 is being used

Add to Render environment variables:
```
PYTHON_VERSION = 3.9.18
```

### Issue: "Application failed to start"

**Check logs** in Render dashboard for specific error

Common fixes:
- Verify `Procfile` has: `web: gunicorn app:app`
- Check `requirements.txt` includes all dependencies
- Ensure no syntax errors in `app.py`

### Issue: "502 Bad Gateway"

**Cause:** App is still starting up (takes ~30-60 seconds on free tier)

**Solution:** Wait a minute and refresh

### Issue: Plots not showing

**Not a deployment issue** - this is browser/JavaScript

Check:
- Browser console (F12) for errors
- Hard refresh page (Cmd+Shift+R)
- Try different browser

---

## 💰 Render Free Tier Limits

**What's Included:**
- ✅ 750 hours/month (plenty for personal projects)
- ✅ Automatic HTTPS
- ✅ Custom domains
- ✅ Auto-deploy from GitHub
- ✅ Build minutes included

**Limitations:**
- Sleeps after 15 minutes of inactivity
- First request takes ~30 seconds to wake up
- 512 MB RAM
- Shared CPU

**If you need always-on:** Upgrade to $7/month Starter plan

---

## 🔐 Security Best Practices

### ✅ Already Done:
- Flask SECRET_KEY uses environment variable
- No hardcoded credentials
- HTTPS enabled by default on Render
- No user data collection

### 🔒 Additional (Optional):
- Enable CORS if needed for API access
- Add rate limiting for API endpoints (not needed for this app)
- Monitor logs in Render dashboard

---

## 📊 Monitoring Your App

**Render Dashboard provides:**
- Real-time logs
- CPU/Memory usage
- Request metrics
- Deployment history
- Error tracking

**Access logs:**
1. Go to Render dashboard
2. Click your service
3. Click "Logs" tab
4. See real-time output

---

## 🚀 Going Live Checklist

Before sharing your URL:

- [ ] App deploys successfully
- [ ] Home page loads
- [ ] All navigation links work
- [ ] Stratification page shows plots
- [ ] Models page loads data
- [ ] PWP simulator runs without errors
- [ ] API endpoints return valid JSON
- [ ] No errors in browser console
- [ ] Tested on mobile/tablet
- [ ] Checked Render logs for errors

---

## 🎉 You're Live!

Share your app:
```
https://oceanography-app.onrender.com
```

**Add to your CV/Resume:**
- Link to live demo
- Link to GitHub repo
- Mention it's based on your published research

**Share on social media:**
- Twitter/X: "Check out my interactive oceanography research app!"
- LinkedIn: Add to projects section
- ResearchGate: Share with colleagues

---

## Need Help?

- **Render Docs:** https://render.com/docs
- **Community:** https://community.render.com
- **Status:** https://status.render.com

Your app is ready to deploy! 🌊🚀
