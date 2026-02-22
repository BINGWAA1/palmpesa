# Quick Deployment Guide

## Fastest Options (5 minutes)

### Option 1: Render.com (Recommended - Free Tier Available)

1. Go to https://render.com and sign up
2. Click "New +" → "Web Service"
3. Choose "Deploy from GitHub" or "Public Git repository"
4. If using GitHub:
   - Connect your GitHub account
   - Select the repository
5. If using public repo:
   - Enter: `https://github.com/yourusername/palmpesa-test-app`
6. Configure:
   - **Name:** `palmpesa-test`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** Free
7. Click "Create Web Service"
8. Wait 2-3 minutes for deployment
9. Access your app at: `https://palmpesa-test.onrender.com`

### Option 2: Railway.app (Easiest - No Config Needed)

1. Go to https://railway.app and sign up
2. Click "New Project" → "Deploy from GitHub repo"
3. Connect GitHub and select repository
4. Railway auto-detects Python and deploys
5. Click on deployment to get URL
6. Access your app at: `https://palmpesa-test.up.railway.app`

### Option 3: Heroku (Classic Choice)

```bash
# Install Heroku CLI
# Windows: Download from https://devcenter.heroku.com/articles/heroku-cli
# Mac: brew install heroku/brew/heroku
# Linux: curl https://cli-assets.heroku.com/install.sh | sh

# Login
heroku login

# Create app
heroku create palmpesa-test-$(date +%s)

# Deploy
git init
git add .
git commit -m "Deploy PalmPesa test app"
git push heroku main

# Open
heroku open
```

### Option 4: Vercel (Serverless)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy (from palmpesa-test-app directory)
vercel

# Follow prompts:
# - Set up and deploy? Yes
# - Which scope? Your account
# - Link to existing project? No
# - Project name? palmpesa-test
# - Directory? ./
# - Override settings? No

# Your app will be live at: https://palmpesa-test.vercel.app
```

## Testing Multiple Platforms Strategy

To identify which hosting platforms work with PalmPesa:

1. **Deploy to 3-5 different platforms** (Render, Railway, Heroku, Vercel, etc.)
2. **For each deployment:**
   - Open the app URL
   - Note the "Public IP" shown on the page
   - Click "Run Connectivity Tests"
   - Try "Send STK Push" with a test phone number
3. **Record results:**
   - ✅ HTTP 200 = Platform works (IP is whitelisted)
   - ❌ HTTP 403/405 = Platform blocked (IP needs whitelisting)
4. **Contact PalmPesa** with working IPs or request whitelisting for blocked IPs

## Platform Comparison

| Platform | Free Tier | Deploy Time | Best For |
|----------|-----------|-------------|----------|
| Render | ✅ Yes | 3-5 min | Production-ready apps |
| Railway | ✅ Yes (limited) | 2-3 min | Quick testing |
| Heroku | ✅ Yes (limited) | 3-4 min | Established platform |
| Vercel | ✅ Yes | 1-2 min | Serverless/edge |
| PythonAnywhere | ✅ Yes | 5-10 min | Python-specific |
| Google Cloud Run | 💰 Pay-as-you-go | 5-7 min | Enterprise |
| AWS Elastic Beanstalk | 💰 Pay-as-you-go | 10-15 min | AWS ecosystem |

## After Deployment

1. **Test immediately** - APIs may have different IPs per deployment
2. **Save the URL** - You'll need it for testing
3. **Document the IP** - Note which IPs work/don't work
4. **Contact PalmPesa** - Provide list of IPs to whitelist

## Troubleshooting

### "Application Error" or "502 Bad Gateway"
- Wait 1-2 minutes for app to fully start
- Check platform logs for errors
- Verify `requirements.txt` is correct

### "Module not found" errors
- Ensure all files are uploaded
- Check that `templates/` folder exists
- Verify `requirements.txt` includes all dependencies

### Can't access the app
- Check if platform requires credit card (even for free tier)
- Verify deployment completed successfully
- Try accessing via HTTPS (not HTTP)

## Need Help?

1. Check platform-specific documentation
2. Review deployment logs in platform dashboard
3. Test locally first: `python app.py` then visit `http://localhost:5000`
