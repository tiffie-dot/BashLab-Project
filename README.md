# BashLab Events - Django Event Management Platform

A modern, responsive event registration platform built with Django, featuring user authentication, payment simulation, QR code generation, and admin management.

## Features

- **Modern UI/UX**: Clean design with dark mode support
- **User Authentication**: Registration, login, and user management
- **Event Management**: Create and manage events with pricing tiers
- **Payment Simulation**: Mock payment flow with QR code generation
- **Email Notifications**: Automated email confirmations
- **Admin Dashboard**: Full Django admin interface for event management
- **Responsive Design**: Mobile-friendly interface

## Local Development

### Prerequisites
- Python 3.8+
- pip
- virtualenv

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/bashlab-events.git
   cd bashlab-events
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Open http://127.0.0.1:8000/ in your browser

## Deployment

This is a Django web application that requires a server environment. GitHub Pages only serves static sites. To deploy this application, use one of these platforms:

### Recommended: PythonAnywhere (Free tier available)
1. Sign up at https://www.pythonanywhere.com/
2. Create a new web app
3. Upload your code via Git or manual upload
4. Configure the web app settings
5. Set up your database and run migrations

### Other Options:
- **Heroku**: https://www.heroku.com/
- **Railway**: https://railway.app/
- **Render**: https://render.com/
- **DigitalOcean App Platform**: https://www.digitalocean.com/products/app-platform/

## Tech Stack

- **Backend**: Django 6.0.3
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: HTML5, CSS3, JavaScript
- **Libraries**: qrcode, Pillow, Django REST Framework
- **Styling**: Custom CSS with CSS Variables

## Project Structure

```
bashlab-events/
├── BashLab/              # Main Django project
├── events/               # Main app
│   ├── models.py         # Database models
│   ├── views.py          # View logic
│   ├── templates/        # HTML templates
│   ├── static/           # CSS, JS, images
│   └── migrations/       # Database migrations
├── media/                # User uploaded files
├── db.sqlite3           # SQLite database
└── manage.py            # Django management script
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test locally
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).
