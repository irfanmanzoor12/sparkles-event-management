# Sparkles Event Management System - Vercel Deployment Guide

**Stack:** Vercel + GitHub + Python + Streamlit + OpenAI Agents SDK

---

## Step 1: Create GitHub Repository

### Via GitHub Website:
1. Go to **https://github.com/new**
2. Create repository:
   - **Name:** `sparkles-event-management`
   - **Description:** "Agentic system for event organization, invoicing, and tax reporting"
   - **Visibility:** Public or Private
   - **Do NOT** initialize with any files

3. Click **Create repository**

---

## Step 2: Push Local Code to GitHub

In your terminal, run these commands:

```bash
cd C:\Users\Irfan\Desktop\cloude

# Add GitHub as remote
git remote add origin https://github.com/irfanmanzoor12/sparkles-event-management.git

# Rename branch to main (GitHub default)
git branch -M main

# Push to GitHub
git push -u origin main
```

**Expected output:**
```
Enumerating objects: 16, done.
Counting objects: 100% (16/16), done.
...
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

✅ Your code is now on GitHub!

---

## Step 3: Deploy on Vercel

### 3.1 Connect GitHub to Vercel

1. Go to **https://vercel.com/dashboard**
2. Sign in with GitHub
3. Click **Add New Project**
4. Click **Import Git Repository**
5. Find and select: `irfanmanzoor12/sparkles-event-management`
6. Click **Import**

### 3.2 Configure Project Settings

**Framework Preset:** Select **Other** (since we're using Streamlit with Python)

**Build & Output Settings:**
- **Build Command:** `pip install -r requirements.txt && python scripts/init_db.py`
- **Output Directory:** `.`
- **Install Command:** `pip install -r requirements.txt`

### 3.3 Set Environment Variables

Click **Environment Variables** and add:

```
OPENAI_API_KEY = your_openai_api_key_here
DATABASE_PATH = ./data/events.db
COMPANY_NAME = Sparkles by Hina
CURRENCY = PKR
```

### 3.4 Deploy

Click **Deploy** and wait for build to complete.

✅ Your app will be live at: `https://sparkles-event-management.vercel.app`

---

## Step 4: Configure Streamlit for Vercel

Streamlit needs special configuration to run on Vercel. The `.streamlit/config.toml` is already set up, but make sure your `app/dashboard.py` has this header:

```python
import streamlit as st

st.set_page_config(
    page_title="Sparkles Event Management",
    page_icon="✨",
    layout="wide"
)
```

---

## Step 5: Local Development & Testing

### Install Dependencies:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Initialize Database:
```bash
python scripts/init_db.py
```

### Run Locally:
```bash
streamlit run app/dashboard.py
```

Access at: **http://localhost:8501**

---

## Step 6: GitHub Workflow (Development → Production)

Every push to `main` automatically deploys to Vercel!

```bash
# 1. Make your changes
# 2. Test locally
# 3. Then push to GitHub:

git add .
git commit -m "Feature: Add invoice generation agent"
git push origin main

# Vercel automatically deploys your changes!
```

---

## Step 7: Monitor Deployments

1. Go to **https://vercel.com/dashboard**
2. Click on your project: `sparkles-event-management`
3. See:
   - **Deployments** tab: See all deployments
   - **Logs** tab: Debug any issues
   - **Settings** tab: Change configuration

---

## Useful URLs

| Environment | URL |
|------------|-----|
| **Local Development** | http://localhost:8501 |
| **Production (Vercel)** | https://sparkles-event-management.vercel.app |
| **GitHub Repository** | https://github.com/irfanmanzoor12/sparkles-event-management |
| **Vercel Dashboard** | https://vercel.com/dashboard |

---

## Troubleshooting

### Problem: Build fails on Vercel
**Solution:**
- Check build logs in Vercel Dashboard
- Verify `requirements.txt` has all dependencies
- Ensure `scripts/init_db.py` runs without errors
- Check for typos in environment variables

### Problem: "Module not found" error
**Solution:**
- Add the missing module to `requirements.txt`
- Re-deploy: `git push origin main`

### Problem: Database not initializing
**Solution:**
- Check that `data/` directory is writable
- Verify database path in `.env` matches `core/config.py`
- Run locally first: `python scripts/init_db.py`

### Problem: OPENAI_API_KEY not working
**Solution:**
- Verify key is set in Vercel Environment Variables
- Make sure key has no extra spaces
- Test locally with `.env` file first

---

## Database on Vercel

**Important Notes:**

1. **SQLite Limitations on Vercel:**
   - Vercel's filesystem is ephemeral (resets on redeploy)
   - SQLite database may be lost after deployment

2. **Solutions (Pick One):**

   **Option A: Use Vercel KV (Recommended)**
   - Free key-value store by Vercel
   - Data persists across deployments
   - Setup in Vercel Dashboard
   - (We'll integrate this in Phase 2)

   **Option B: Export/Backup**
   - Download database before each deployment
   - Re-upload if needed
   - (Good for development)

   **Option C: Local Development Only**
   - Keep database local during development
   - Use Vercel for frontend only
   - (Current approach - works fine for now)

**For now:** Use Option C - develop locally, database stays local.

---

## Next Steps After Deployment

1. ✅ Push code to GitHub
2. ✅ Deploy to Vercel
3. → Build the Streamlit dashboard (`app/dashboard.py`)
4. → Implement the 5 agents
5. → Test end-to-end
6. → Monitor and iterate

---

## Quick Reference Commands

```bash
# View git status
git status

# Add all changes
git add .

# Commit changes
git commit -m "Your message"

# Push to GitHub (triggers Vercel deploy)
git push origin main

# Pull latest from GitHub
git pull origin main

# Check git log
git log --oneline
```

---

**Ready to go?** Your infrastructure is set up. Next: Build the agents! 🚀

Last Updated: November 16, 2025
