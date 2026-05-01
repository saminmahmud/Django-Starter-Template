# Django Starter Template

A modern Django 6.0 starter template with user authentication, custom user model, and image upload functionality.

## Features

✨ **Key Features:**
- **Django 6.0.4** - Latest Django framework
- **Custom User Model** - Extended Django AbstractUser with image field
- **User Authentication** - Django-allauth integration for authentication
- **User Profiles** - One-to-One Profile model for additional user information
- **Image Upload** - Pillow integration for image handling with automatic cleanup
- **Environment Variables** - python-decouple for secure configuration
- **Static Files & Media** - Properly configured static and media directories
- **Template System** - Base templates with layouts and includes for reusability
- **Admin Interface** - Pre-configured Django admin with custom fieldsets

## Dependencies

- **django** >= 6.0.4 - Web framework
- **django-allauth** >= 65.16.1 - Authentication (Signup, Login, Social Auth)
- **django-cleanup** >= 9.0.0 - Automatic cleanup of unused files
- **pillow** >= 12.2.0 - Image processing
- **python-decouple** >= 3.8 - Environment variable management
- **whitenoise** >= 6.12.0 - Static file serving for production

## Installation

### Prerequisites
- Python >= 3.14
- pip or uv (Python package manager)

### Setup Steps

1. **Clone the project**
   ```bash
    git clone https://github.com/saminmahmud/Django-Starter-Template.git
    cd Django-Starter-Template
   ```

2. **Create a virtual environment** (using uv)
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   uv pip install -e .
   # OR using pip
   pip install -r requirements.txt
   ```

4. **Create .env file** (for environment variables)
   ```bash
   cp .env.example .env
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

8. **Run development server**
   ```bash
   python manage.py runserver
   ```

   Access the application at `http://127.0.0.1:8000/`

### Authentication
- Django-allauth handles signup, login, and social authentication
- Configured templates in `templates/` directory
- Email verification available

## Configuration

### Settings (a_core/settings.py)
- **INSTALLED_APPS** - Includes all installed Django and third-party apps
- **DATABASES** - SQLite by default (configure for production)
- **TEMPLATES** - Template directories configured
- **STATIC_URL** - Static files URL (`/static/`)
- **MEDIA_URL** - Media files URL (`/media/`)

### Admin Configuration (a_users/admin.py)
CustomUserAdmin uses fieldsets to organize admin form:
```python
fieldsets = UserAdmin.fieldsets + (
    (None, {'fields': ('image',)}),
)
```

## Templates

The template system uses a modular approach:

- **base.html** - Base template with HTML structure
- **layouts/** - Page layout templates (blank, box, page)
- **includes/** - Reusable template components (header, messages)
- **partials/** - Template fragments for common elements

## Static Files & Media

- **Static files** - CSS, JavaScript, images at `/static/`
- **Media files** - User uploads (avatars) at `/media/`
- **django-cleanup** - Automatically removes old files when updated

## Support

For issues or questions, please create an issue in the repository.

---

Happy coding! 🚀