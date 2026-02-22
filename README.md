# PalmPesa API Test Application

A standalone Flask web application to test PalmPesa STK Push API from different hosting platforms.

## Features

- 🔌 **Connectivity Tests** - Test DNS, HTTPS, and API endpoint reachability
- 💳 **STK Push Testing** - Send test STK push payments
- 🔍 **Order Status Check** - Check payment status by order ID
- 📍 **Server Info Display** - Shows hostname, local IP, and public IP
- 📊 **Detailed Logging** - Full request/response logging for debugging

## Quick Start (Local Testing)

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py

# Open browser
http://localhost:5000
```

## Deploy to Different Platforms

### 1. Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create new app
heroku create palmpesa-test-app

# Deploy
git init
git add .
git commit -m "Initial commit"
git push heroku main

# Open app
heroku open
```

### 2. Deploy to Render

1. Go to https://render.com
2. Click "New +" → "Web Service"
3. Connect your GitHub repo or upload files
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment:** Python 3
5. Click "Create Web Service"

### 3. Deploy to Railway

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Initialize project
railway init

# Deploy
railway up

# Open app
railway open
```

### 4. Deploy to PythonAnywhere

1. Go to https://www.pythonanywhere.com
2. Create account and go to "Web" tab
3. Click "Add a new web app"
4. Choose Flask and Python 3.11
5. Upload files to `/home/yourusername/mysite/`
6. Edit WSGI configuration file:
   ```python
   import sys
   path = '/home/yourusername/mysite'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```
7. Reload web app

### 5. Deploy to Google Cloud Run

```bash
# Create Dockerfile (see below)
# Build and deploy
gcloud run deploy palmpesa-test --source .
```

### 6. Deploy to AWS Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.11 palmpesa-test

# Create environment and deploy
eb create palmpesa-test-env
eb open
```

### 7. Deploy to DigitalOcean App Platform

1. Go to https://cloud.digitalocean.com/apps
2. Click "Create App"
3. Connect GitHub repo or upload
4. DigitalOcean will auto-detect Flask app
5. Click "Deploy"

### 8. Deploy to Vercel (Serverless)

Create `vercel.json`:
```json
{
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

Then:
```bash
npm i -g vercel
vercel
```

## Optional: Dockerfile for Container Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
```

## Testing Strategy

1. **Deploy to multiple platforms** (Heroku, Render, Railway, etc.)
2. **Run connectivity tests** on each platform
3. **Test STK push** from each platform
4. **Compare results** to identify which IPs work

## Expected Results

- ✅ **200 OK** - Platform IP is whitelisted by PalmPesa
- ❌ **403 Forbidden** - Platform IP is blocked by PalmPesa firewall
- ❌ **405 Not Allowed** - Same as 403 (misleading error message)

## Configuration

Edit `app.py` to change PalmPesa credentials:
```python
PALMPESA_CONFIG = {
    'api_url': 'https://palmpesa.drmlelwa.co.tz/api',
    'api_token': 'YOUR_API_TOKEN',
    'user_id': 'YOUR_USER_ID'
}
```

## Troubleshooting

### Issue: 403 Forbidden
**Solution:** Contact PalmPesa support to whitelist the platform's IP address

### Issue: Connection timeout
**Solution:** Check if platform allows outbound HTTPS connections

### Issue: SSL verification error
**Solution:** App already uses `verify=False` - should work on all platforms

## Security Note

This is a TEST application. For production:
- Store credentials in environment variables
- Add authentication
- Enable SSL verification
- Add rate limiting
- Remove verbose logging

## Support

If you encounter issues:
1. Check the detailed logs in the web interface
2. Note the server's public IP address
3. Contact PalmPesa support with the IP to whitelist
