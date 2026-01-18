# Deployment Guide - Share Your Oceanography App Online

## 🎯 Quickest Way: Deploy to Render (5 minutes)

### Step 1: Prepare Your Code

Your app is already configured! I've added:
- ✅ `render.yaml` - Render configuration
- ✅ `runtime.txt` - Python version specification
- ✅ `Procfile` - Start command
- ✅ `requirements.txt` - Already had this

### Step 2: Push to GitHub

```bash
cd /Users/patrickold/Documents/Projects/oceanography-app

# Initialize git if not already done
git init

# Add all files
git add .

# Commit
git commit -m "Oceanography Flask app ready for deployment"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/oceanography-app.git
git branch -M main
git push -u origin main
```

### Step 3: Deploy on Render

1. Go to [render.com](https://render.com) and sign up (free)
2. Click **"New +"** → **"Web Service"**
3. Click **"Connect account"** to link GitHub
4. Select your `oceanography-app` repository
5. Configure:
   - **Name:** `oceanography-app` (or anything you want)
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Plan:** Select "Free"
6. Click **"Create Web Service"**

**That's it!** Your app will be live at `https://oceanography-app.onrender.com` (or whatever name you chose)

⚠️ **Note:** Free tier sleeps after 15 min of inactivity. First load takes ~30 seconds.

---

## Alternative: PythonAnywhere (Very Easy)

### Step 1: Sign Up
1. Go to [pythonanywhere.com](https://www.pythonanywhere.com)
2. Create free "Beginner" account

### Step 2: Upload Files
1. Go to **Files** tab
2. Upload your project as a zip OR use Git:
   ```bash
   git clone https://github.com/YOUR_USERNAME/oceanography-app.git
   ```

### Step 3: Setup Virtual Environment
Open a **Bash console** and run:
```bash
mkvirtualenv --python=/usr/bin/python3.9 oceanography-env
cd oceanography-app
pip install -r requirements.txt
```

### Step 4: Configure Web App
1. Go to **Web** tab
2. Click **"Add a new web app"**
3. Choose **"Manual configuration"** → **Python 3.9**
4. In **Code** section:
   - Source code: `/home/yourusername/oceanography-app`
   - Working directory: `/home/yourusername/oceanography-app`
5. In **Virtualenv** section:
   - Enter: `/home/yourusername/.virtualenvs/oceanography-env`
6. Click on **WSGI configuration file** and edit it:

```python
import sys
import os

# Add your project directory
project_home = '/home/yourusername/oceanography-app'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

# Import Flask app
from app import app as application
```

7. Click **Save**
8. Click green **"Reload"** button

**Your app will be at:** `https://yourusername.pythonanywhere.com`

---

## Alternative: Railway (Modern UI)

### Quick Deploy
1. Go to [railway.app](https://railway.app)
2. Click **"Start a New Project"**
3. Select **"Deploy from GitHub repo"**
4. Authorize Railway to access your GitHub
5. Select your repo
6. Railway auto-detects settings
7. Click **"Deploy"**

Add environment variable if needed:
- `PYTHON_VERSION` = `3.9`

**Your app will be at:** Auto-generated URL like `https://oceanography-app.up.railway.app`

---

## Alternative: Heroku (Classic Choice)

⚠️ **Note:** Heroku no longer has a free tier (starts at $5/month)

If you're willing to pay:

```bash
# Install Heroku CLI
brew tap heroku/brew && brew install heroku

# Login
heroku login

# Create app
heroku create oceanography-app

# Set Python version
heroku config:set PYTHON_VERSION=3.9.18

# Deploy
git push heroku main

# Open app
heroku open
```

---

## Comparison Table

| Platform | Free Tier | Setup Time | Custom Domain | Sleep Time |
|----------|-----------|------------|---------------|------------|
| **Render** | ✅ Yes | 5 min | ✅ Yes | 15 min inactive |
| **PythonAnywhere** | ✅ Yes | 10 min | ❌ No (paid) | Never |
| **Railway** | ✅ Yes (limited) | 3 min | ✅ Yes | No |
| **Vercel** | ✅ Yes | 5 min | ✅ Yes | No |
| **Heroku** | ❌ No ($5+) | 5 min | ✅ Yes | No |

---

## Recommended for You: Render

**Why Render?**
- ✅ Completely free
- ✅ GitHub integration (auto-deploy on push)
- ✅ Automatic HTTPS
- ✅ Custom domains supported
- ✅ Easy to use
- ✅ Great for Flask apps

**Limitations:**
- Sleeps after 15 min of inactivity (first load takes ~30 sec to wake up)
- 750 hours/month free tier

---

## Quick Start with Render (Detailed)

### 1. Create GitHub Repository

If you don't have the code on GitHub yet:

```bash
cd /Users/patrickold/Documents/Projects/oceanography-app

# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - North Pacific Stratification App"

# Create repo on GitHub.com, then:
git remote add origin https://github.com/YOUR_USERNAME/oceanography-app.git
git branch -M main
git push -u origin main
```

### 2. Deploy to Render

1. **Sign up:** https://render.com (use GitHub login)
2. **Dashboard:** Click "New +" → "Web Service"
3. **Connect repo:** Find and select your `oceanography-app` repo
4. **Configure:**
   ```
   Name: oceanography-app
   Environment: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app
   ```
5. **Advanced:** Add environment variable:
   - Key: `PYTHON_VERSION`
   - Value: `3.9.18`
6. **Deploy:** Click "Create Web Service"

### 3. Share Your App!

Your app will be live at:
```
https://oceanography-app.onrender.com
```

Share this URL with anyone! 🎉

---

## Troubleshooting Deployment

### Issue: "seawater not found"
**Solution:** Make sure `requirements.txt` includes `seawater==3.3.4`

### Issue: "Application failed to start"
**Solution:** Check that:
- `runtime.txt` specifies Python 3.9
- `Procfile` has: `web: gunicorn app:app`
- All dependencies in `requirements.txt`

### Issue: "Module not found" errors
**Solution:** Make sure you're using Python 3.9 (seawater requires it)

### Issue: App works locally but not online
**Solution:**
- Check platform logs for specific errors
- Ensure `gunicorn` is in requirements.txt
- Verify file paths are relative, not absolute

---

## Making Changes After Deployment

### With Render (Auto-Deploy):
```bash
# Make your changes
git add .
git commit -m "Updated visualization"
git push origin main
# Render automatically redeploys!
```

### With PythonAnywhere:
1. Upload changed files
2. Click "Reload" button in Web tab

---

## Cost Comparison

| Platform | Free Tier | Paid Option |
|----------|-----------|-------------|
| Render | 750 hrs/month free | $7/month for always-on |
| PythonAnywhere | 1 app, limited CPU | $5/month for more |
| Railway | $5 free credit/month | $5/month minimum |
| Vercel | Unlimited deployments | $20/month for teams |

---

## Next Steps

1. **Choose a platform** (I recommend Render for easiest start)
2. **Push code to GitHub** (if not already there)
3. **Follow deployment steps** above
4. **Share your URL** with colleagues!

Your oceanography research is about to be accessible worldwide! 🌊🌍
