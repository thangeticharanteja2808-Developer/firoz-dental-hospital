# Firoz Dental Hospital Website

A complete Django-based website for Firoz Dental Hospital, Tirupati.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py migrate

# 3. Load sample data (services, testimonials, FAQs, blog)
python manage.py loaddata clinic/fixtures/initial_data.json

# 4. Create admin account
python manage.py createsuperuser

# 5. Collect static files
python manage.py collectstatic

# 6. Start the server
python manage.py runserver
```

Open http://127.0.0.1:8000 in your browser.

Admin panel: http://127.0.0.1:8000/admin/

## Pages
- Home: `/`
- About: `/about/`
- Services: `/services/`
- Individual Service: `/services/<slug>/`
- Testimonials: `/testimonials/`
- Blog: `/blog/`
- Book Appointment: `/appointment/`
- Contact: `/contact/`

## Admin Features
Log in to `/admin/` to:
- Manage all dental services
- View and update appointments (mark as confirmed/completed)
- Approve patient testimonials
- Create and publish blog posts
- Manage FAQs

## Deployment (Ubuntu/VPS)

```bash
# Install Nginx and Gunicorn
pip install gunicorn whitenoise
sudo apt install nginx

# Gunicorn
gunicorn firoz_dental_website.wsgi:application --bind 0.0.0.0:8000

# Nginx config: /etc/nginx/sites-available/firoz_dental
server {
    listen 80;
    server_name yourdomain.com;

    location /static/ {
        root /path/to/firoz_dental_website;
    }

    location /media/ {
        root /path/to/firoz_dental_website;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Project Structure
```
firoz_dental_website/
├── clinic/                  # Main app
│   ├── models.py            # Service, Testimonial, Appointment, Blog, FAQ
│   ├── views.py             # All page views
│   ├── urls.py              # URL routing
│   ├── forms.py             # Appointment form
│   ├── admin.py             # Admin panel configuration
│   └── fixtures/            # Sample data
├── templates/clinic/        # All HTML templates
├── static/                  # CSS, JS, Images
│   ├── css/style.css
│   └── js/main.js
├── media/                   # Uploaded images
├── requirements.txt
├── setup.sh                 # One-command setup
└── README.md
```
