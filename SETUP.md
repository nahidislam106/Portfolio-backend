# Django Backend Setup Guide

## Quick Start

### 1. Install Python Dependencies

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

Create `.env` file in backend directory:

```bash
cp .env.example .env
```

Edit `.env`:
```env
SECRET_KEY=your-very-secret-key-here-change-this
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 3. Initialize Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Admin User

```bash
python manage.py createsuperuser
```

Follow prompts to create username and password.

### 5. Load Initial Data (Optional)

You can create a data fixture to load initial data:

```bash
python manage.py shell
```

Then in Python shell:

```python
from api.models import PersonalData, Skill

# Create personal data
PersonalData.objects.create(
    name="Nahid Islam",
    designation="Software Developer",
    description="Your description here...",
    email="your-email@example.com",
    github="https://github.com/nahidislam106",
    linkedin="https://www.linkedin.com/in/nahidislamecehstu/",
    facebook="https://web.facebook.com/Nahid.Islam.2302106",
    resume="https://docs.google.com/document/d/1P4PpzOUK0XAAJGkTRrvVKjO8iSnRuI-uQvNkhf1KIQE/edit?usp=sharing"
)

# Add some skills
skills = ["HTML", "CSS", "JavaScript", "React", "Next JS", "Python", "Django", "PostgreSQL", "Git", "Docker"]
for i, skill in enumerate(skills):
    Skill.objects.create(name=skill, order=i)

exit()
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Backend API is now running at: `http://localhost:8000/api/`

### 7. Access Admin Panel

Open browser: `http://localhost:8000/admin`

Login with your superuser credentials and start adding content!

## API Endpoints

- `http://localhost:8000/api/personal-data/` - Personal information
- `http://localhost:8000/api/experiences/` - Work experiences
- `http://localhost:8000/api/education/` - Education history
- `http://localhost:8000/api/skills/` - Technical skills
- `http://localhost:8000/api/projects/` - Portfolio projects
- `http://localhost:8000/api/blogs/` - Blog posts
- `http://localhost:8000/api/contact/` - Contact form endpoint

## Models Overview

### PersonalData
- Single entry with all your personal information
- Profile picture upload support
- Social media links

### Experience
- Multiple entries for work history
- Order field for custom sorting

### Education
- Multiple entries for educational background
- Order field for custom sorting

### Skill
- Simple skill names
- Order field for display sequence

### Project
- Portfolio projects
- JSON field for tools/technologies
- Links to demo and code

### Blog
- Blog post entries
- Support for external blog links (dev.to, Medium, etc.)
- Cover image URLs

### ContactMessage
- Stores messages from contact form
- Mark as read/unread in admin

## Production Setup

### Using PostgreSQL

1. Install psycopg2:
```bash
pip install psycopg2-binary
```

2. Update settings.py:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Security Checklist

- [ ] Change `SECRET_KEY` to a random string
- [ ] Set `DEBUG=False`
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Update `CORS_ALLOWED_ORIGINS` with your frontend URL
- [ ] Use environment variables for sensitive data
- [ ] Set up HTTPS
- [ ] Configure static files serving
- [ ] Set up media files storage (AWS S3, etc.)

### Deployment

#### Option 1: Railway
1. Create Railway account
2. Install Railway CLI
3. Deploy:
```bash
railway login
railway init
railway up
```

#### Option 2: Heroku
1. Create Heroku account
2. Install Heroku CLI
3. Deploy:
```bash
heroku login
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

#### Option 3: DigitalOcean/AWS EC2
1. Set up Ubuntu server
2. Install dependencies
3. Configure Nginx + Gunicorn
4. Set up SSL with Let's Encrypt

## Troubleshooting

### Migration Issues
```bash
python manage.py makemigrations --empty api
python manage.py migrate --fake
```

### Reset Database
```bash
python manage.py flush
python manage.py migrate
```

### Check API Endpoints
```bash
python manage.py show_urls  # If django-extensions installed
```

Or visit: `http://localhost:8000/api/` for browsable API

## Support

For issues or questions, please open an issue on GitHub.
