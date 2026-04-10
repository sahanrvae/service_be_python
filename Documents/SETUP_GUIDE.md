# Django Backend Setup Guide

This document outlines all the steps taken to set up the Django backend project for Service_BE_Python.

---

## Table of Contents
1. [Environment Setup](#environment-setup)
2. [Django Installation](#django-installation)
3. [Django Project Structure](#django-project-structure)
4. [Project Updates](#project-updates)
5. [Current Project Structure](#current-project-structure)
6. [Next Steps](#next-steps)

---

## Environment Setup

### Step 1: Configure Python Virtual Environment

**Command:**
```bash
configure_python_environment /path/to/service_be_python
```

**Explanation:**
- A Python virtual environment was already present in the `.venv` folder
- Environment Type: Virtual Environment
- Python Version: 3.14.3
- Command Prefix: `/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python`

**Why?**
Virtual environments isolate project dependencies from the system Python, preventing version conflicts and ensuring reproducibility.

---

## Django Installation

### Step 2: Install Django Package

**Command:**
```bash
pip install django
```

**Executed as:**
```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python -m pip install django
```

**Explanation:**
Django is a full-featured Python web framework that provides:
- ORM (Object-Relational Mapping) for database operations
- Admin interface
- URL routing
- Template engine
- Authentication and authorization
- Security features

**Result:** Django was successfully installed

---

## Django Project Structure

### Step 3: Create Django Project (myproject)

**Command:**
```bash
python -m django startproject myproject .
```

**Executed as:**
```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python -m django startproject myproject .
```

**Explanation:**
- Creates a Django project named `myproject`
- The `.` specifies the current directory (no subdirectory created)
- Creates the following files and folders:
  - `manage.py` - Django command utility for project management
  - `myproject/` - Project configuration folder containing:
    - `__init__.py` - Package initialization
    - `settings.py` - Project configuration (database, installed apps, middleware, etc.)
    - `urls.py` - Main URL routing configuration
    - `asgi.py` - ASGI server entry point
    - `wsgi.py` - WSGI server entry point

**Result:** Django project structure was created

---

### Step 4: Create First Django App (api)

**Command:**
```bash
python manage.py startapp api
```

**Executed as:**
```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python manage.py startapp api
```

**Explanation:**
- Creates a reusable Django app named `api`
- Apps in Django are collections of models, views, and URLs for specific functionality
- Creates the following structure:
  - `admin.py` - Django admin configuration
  - `apps.py` - App configuration
  - `models.py` - Database models (ORM)
  - `tests.py` - Unit tests
  - `views.py` - Request handlers and business logic
  - `migrations/` - Database migration files for schema changes

**Result:** Django app `api` was created

---

## Project Updates

### Step 5: Remove myproject Directory

**Command:**
```bash
rm -rf myproject
```

**Explanation:**
- The initial `myproject` directory was removed as part of project restructuring
- This was temporary scaffolding that wasn't needed for the final structure

**Reason:** Project structure simplification - focusing on app-based architecture without a separate project configuration folder at the root level

---

### Step 6: Create New Django App (service_layer_mongo)

**Command:**
```bash
python manage.py startapp service_layer_mongo
```

**Executed as:**
```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python manage.py startapp service_layer_mongo
```

**Explanation:**
- Creates a new Django app named `service_layer_mongo`
- This app is designed to handle MongoDB operations and service layer logic
- Creates the standard Django app structure with all necessary modules

**Result:** Django app `service_layer_mongo` was created

---

## Current Project Structure

```
service_be_python/
├── .git/                          # Git repository files
├── .gitignore                     # Git ignore file
├── .venv/                         # Python virtual environment
├── LICENSE                        # License file
├── Documents/                     # Documentation folder (this file)
├── manage.py                      # Django management utility
├── api/                           # Django app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── views.py
│   └── migrations/
├── service_layer_mongo/           # Django app for MongoDB operations
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── views.py
│   └── migrations/
```

---

## Next Steps

### 1. Create Django Project Configuration

You'll need to create a Django project configuration file. Without the removed `myproject` folder, you'll need to either:
- Recreate the project configuration, OR
- Configure Django settings using environment variables

**Command to recreate project configuration:**
```bash
python -m django startproject myproject_config .
```

### 2. Add Apps to INSTALLED_APPS

In your Django settings file, add both apps:
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'api',                      # Add this
    'service_layer_mongo',      # Add this
]
```

### 3. Run Database Migrations

```bash
python manage.py migrate
```

### 4. Create Superuser (for admin access)

```bash
python manage.py createsuperuser
```

### 5. Start Development Server

```bash
python manage.py runserver
```

Server will run at: `http://127.0.0.1:8000/`

### 6. Install MongoDB Driver (if needed)

```bash
pip install pymongo
```

---

## Summary of Executed Commands

| Step | Command | Purpose |
|------|---------|---------|
| 1 | Configure venv | Set up Python environment |
| 2 | `pip install django` | Install Django framework |
| 3 | `django startproject myproject .` | Create Django project structure |
| 4 | `manage.py startapp api` | Create Django app (api) |
| 5 | `rm -rf myproject` | Remove project configuration folder |
| 6 | `manage.py startapp service_layer_mongo` | Create Django app for MongoDB operations |

---

## Environment Details

- **OS:** macOS
- **Python Version:** 3.14.3
- **Virtual Environment Location:** `.venv/`
- **Project Location:** `/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python`
- **Django Version:** Latest (installed via pip)

---

## Additional Notes

- The project uses a virtual environment to isolate dependencies
- Both `api` and `service_layer_mongo` apps follow Django conventions
- The project is set up for MongoDB integration (hence the `service_layer_mongo` app name)
- All standard Django management commands are available via `python manage.py`

For more information on Django, visit: https://docs.djangoproject.com/
