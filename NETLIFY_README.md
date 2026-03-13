# Netlify Deployment (Frontend Only)

Since Netlify doesn't support Django/Python, you can deploy just the static assets (CSS, JS, images) to Netlify and keep the Django backend elsewhere.

## Option 1: Static Export (Not Recommended for Dynamic App)

Django doesn't have built-in static export like Next.js. This approach won't work well for your dynamic event registration app.

## Option 2: Use Netlify for Assets Only

Deploy your static files (CSS, JS, images) to Netlify's CDN, and host the Django app on a Python-supporting platform.

### Steps:
1. Build static files: `python manage.py collectstatic`
2. Upload the `staticfiles/` directory to Netlify
3. Host your Django app on PythonAnywhere, Railway, or Render
4. Update STATIC_URL in settings.py to point to your Netlify CDN URL

This gives you fast asset loading but still requires a Django host.
