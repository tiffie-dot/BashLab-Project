# Deployment Guide for BashLab Events

## Quick Deploy to PythonAnywhere (Free)

### 1. Sign up for PythonAnywhere
Go to https://www.pythonanywhere.com/ and create a free account.

### 2. Create a Web App
1. Go to the **Web** tab
2. Click **Add a new web app**
3. Choose **Manual configuration**
4. Select **Python 3.10** (or latest available)
5. Choose **Django** as the framework

### 3. Upload Your Code
You have two options:

#### Option A: Upload via Git (Recommended)
1. In your PythonAnywhere bash console:
   ```bash
   git clone https://github.com/yourusername/bashlab-events.git
   ```

#### Option B: Upload Files Manually
1. Download your project as a ZIP from GitHub
2. Upload the ZIP file to PythonAnywhere
3. Extract it in your home directory

### 4. Configure the Web App
1. In the **Web** tab, click on your web app
2. Set the **Source code** path to: `/home/yourusername/bashlab-events`
3. Set the **Working directory** to: `/home/yourusername/bashlab-events`
4. Set the **WSGI configuration file** to: `/home/yourusername/bashlab-events/BashLab/wsgi.py`

### 5. Install Dependencies
In your PythonAnywhere bash console:
```bash
cd bashlab-events
pip install -r requirements.txt
```

### 6. Set Up Database
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 7. Configure Static Files
In the Web tab:
1. Go to **Static files** section
2. Add a new static file mapping:
   - URL: `/static/`
   - Directory: `/home/yourusername/bashlab-events/events/static/`

### 8. Configure Media Files (for QR codes)
Add another static file mapping:
- URL: `/media/`
- Directory: `/home/yourusername/bashlab-events/media/`

### 9. Set Environment Variables
In the Web tab, under **Environment variables**:
- Add: `DJANGO_SETTINGS_MODULE = BashLab.settings`
- Add: `DEBUG = False` (for production)

### 10. Reload Your Web App
Click the **Reload** button in the Web tab.

### 11. Access Your Site
Your site should now be live at: `https://yourusername.pythonanywhere.com/`

## Troubleshooting

### Common Issues:

1. **ImportError or ModuleNotFoundError**
   - Make sure all dependencies are installed
   - Check that your virtual environment is activated

2. **Static files not loading**
   - Verify the static file mappings are correct
   - Run `python manage.py collectstatic` if needed

3. **Database errors**
   - Make sure migrations are run
   - Check database file permissions

4. **500 Internal Server Error**
   - Check the error logs in the Web tab
   - Set `DEBUG = True` temporarily to see detailed errors

### Getting Help
- PythonAnywhere has excellent documentation
- Check their forums for common Django deployment issues
- Make sure your `requirements.txt` includes all necessary packages

## Alternative Deployment Options

If PythonAnywhere doesn't work for you, try:

- **Heroku**: https://devcenter.heroku.com/articles/deploying-django
- **Railway**: https://docs.railway.app/
- **Render**: https://docs.render.com/deploy-django
- **DigitalOcean App Platform**: https://docs.digitalocean.com/products/app-platform/

Each has different setup processes but similar concepts.
