# Quick Deploy to Render - 3 Steps

## ⚡ Fastest Path to Online

### Step 1: Push to GitHub (2 minutes)

```bash
cd /Users/patrickold/Documents/Projects/oceanography-app

# If not already a git repo:
git init
git add .
git commit -m "North Pacific Stratification Flask App"

# Create new repo on GitHub.com, then:
git remote add origin https://github.com/YOUR_USERNAME/oceanography-app.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Render (2 minutes)

1. Go to **[render.com](https://render.com)** → Sign up (free)
2. Click **"New +"** → **"Web Service"**
3. Connect GitHub → Select your repo
4. Settings:
   - **Build:** `pip install -r requirements.txt`
   - **Start:** `gunicorn app:app`
5. Click **"Create Web Service"**

### Step 3: Share! (1 second)

Your app is live at:
```
https://oceanography-app.onrender.com
```

**Total time: ~5 minutes** ✨

---

## Files Already Configured ✅

I've created these deployment files for you:
- ✅ `render.yaml` - Render config
- ✅ `Procfile` - Start command
- ✅ `runtime.txt` - Python 3.9
- ✅ `requirements.txt` - All dependencies
- ✅ `.gitignore` - Don't commit junk

**You're ready to deploy!**

---

## Alternative: Even Faster with Render Button

Add this to your GitHub README:

```markdown
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)
```

Then anyone can deploy with one click!

---

## Need Help?

See full guide: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
