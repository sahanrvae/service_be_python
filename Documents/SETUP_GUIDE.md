# Django Backend Setup Guide

This document describes the implemented Django backend scaffold for Service_BE_Python, including the commands used, why each step exists, and how to run the project locally.

---

## 1. Architecture Summary

The backend now follows a service-layer structure aligned with the provided 2025 standards.

```text
service_be_python/
├── api/                       # HTTP layer: serializers, permissions, views, urls, tests
├── service_layer_mongo/       # Business logic, Mongo-oriented services, tasks, signals, models
├── config/                    # Project config, urls, celery bootstrap, settings split by env
│   └── settings/
├── core/                      # Shared backend primitives
├── requirements/              # base, development, production dependency manifests
├── Documents/                 # Project documentation
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── pytest.ini
└── manage.py
```

Design intent:
- `api` owns HTTP concerns only.
- `service_layer_mongo` owns service logic and dependency checks.
- `config` owns environment-specific Django configuration.
- `core` holds shared framework utilities.

---

## 2. Implemented Steps

### Step 1: Configure the Python environment

Command:
```bash
configure_python_environment /Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python
```

Explanation:
- The project uses the existing virtual environment in `.venv`.
- Python commands are executed with the environment-specific interpreter:

```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python
```

Why this matters:
- Keeps dependencies isolated from the system Python.
- Ensures Django, DRF, Celery, and Mongo/Redis libraries stay project-scoped.

### Step 2: Install the backend dependency stack

Command:
```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python -m pip install \
  djangorestframework django-mongodb-backend pymongo celery django-redis redis \
  djangorestframework-simplejwt drf-spectacular python-dotenv gunicorn pytest pytest-django
```

Explanation:
- `djangorestframework`: REST API framework.
- `django-mongodb-backend`: official MongoDB backend target.
- `pymongo`: low-level MongoDB connectivity, used for health checks and direct access patterns.
- `celery`: async task execution.
- `django-redis` and `redis`: cache, session, broker, and result backend integration.
- `djangorestframework-simplejwt`: JWT auth endpoints.
- `drf-spectacular`: OpenAPI schema and Swagger/ReDoc docs.
- `python-dotenv`: environment variable loading from `.env`.
- `gunicorn`: production web server.
- `pytest` and `pytest-django`: test runner and Django integration.

Why this matters:
- Installs the full runtime and developer toolchain needed by the selected standard.

### Step 3: Repair the broken Django project entrypoint

Command:
```bash
python manage.py check
```

Implementation detail:
- `manage.py` was updated to use:

```python
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
```

Explanation:
- The old scaffold pointed to a deleted `myproject.settings` module.
- Without fixing this, all Django commands fail immediately.

Why this matters:
- Restores a runnable Django project.

### Step 4: Create the new config package

Files added:
- `config/asgi.py`
- `config/wsgi.py`
- `config/urls.py`
- `config/celery.py`
- `config/settings/base.py`
- `config/settings/development.py`
- `config/settings/production.py`

Explanation:
- `base.py` contains the shared Django settings.
- `development.py` enables debug-friendly local configuration.
- `production.py` turns on secure defaults.
- `urls.py` exposes admin, versioned API routes, and docs endpoints.
- `celery.py` provides the worker bootstrap.

Why this matters:
- Separates global project concerns from app code.
- Aligns the project with the recommended `config/settings` structure.

### Step 5: Add environment-driven configuration

File added:
- `.env.example`

Command to create a real env file locally:
```bash
cp .env.example .env
```

Explanation:
- The project reads `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `MONGO_URI`, `MONGO_DB_NAME`, `REDIS_URL`, and Celery settings from environment variables.
- If `MONGO_URI` is not set, the scaffold falls back to SQLite so Django can still boot for local checks.

Why this matters:
- Keeps secrets out of source control.
- Supports clean separation between development and production settings.

### Step 6: Wire the API layer

Files added or updated:
- `api/views.py`
- `api/serializers.py`
- `api/permissions.py`
- `api/urls.py`
- `api/tests.py`

Implemented endpoints:
- `GET /api/v1/health/`
- `POST /api/v1/auth/token/`
- `POST /api/v1/auth/token/refresh/`

Explanation:
- The health endpoint is public and intentionally thin.
- It delegates dependency inspection to the service layer.
- JWT token endpoints are exposed from `simplejwt` for immediate authentication support.

Why this matters:
- Keeps the HTTP layer focused on request validation and response delivery.

### Step 7: Build the service-layer app

Files added or updated:
- `service_layer_mongo/services.py`
- `service_layer_mongo/tasks.py`
- `service_layer_mongo/signals.py`
- `service_layer_mongo/models.py`
- `service_layer_mongo/tests.py`

Explanation:
- `services.py` performs health checks for MongoDB and Redis.
- `tasks.py` provides a Celery task example that captures a health snapshot.
- `signals.py` is reserved for lightweight synchronous hooks.
- `models.py` contains a reusable abstract timestamp base model.

Why this matters:
- Establishes the service-layer boundary before domain-specific features are added.

### Step 8: Add shared backend utilities

Files added:
- `core/pagination.py`

Explanation:
- Centralizes pagination behavior for DRF.

Why this matters:
- Prevents repeated per-view pagination configuration.

### Step 9: Add dependency manifests

Files added:
- `requirements/base.txt`
- `requirements/development.txt`
- `requirements/production.txt`

Commands:
```bash
pip install -r requirements/development.txt
```

```bash
pip install -r requirements/production.txt
```

Explanation:
- `base.txt` contains the shared runtime dependencies.
- `development.txt` adds testing and linting tools.
- `production.txt` adds runtime observability packages.

Why this matters:
- Follows the standard of environment-specific pinned dependency manifests.

### Step 10: Add local infrastructure files

Files added:
- `Dockerfile`
- `docker-compose.yml`
- `.dockerignore`

Command:
```bash
docker compose up --build
```

Explanation:
- `web` runs Django.
- `worker` runs Celery.
- `mongo` provides MongoDB.
- `redis` provides cache/session/broker/result backend infrastructure.

Why this matters:
- Makes local development closer to the target runtime environment.

### Step 11: Add test configuration and validate the scaffold

Files added:
- `pytest.ini`

Commands executed:
```bash
python manage.py check
```

```bash
python -m pytest -q
```

Result:
- Django system check: passed.
- Test suite: 2 tests passed.

Why this matters:
- Confirms the project boots and the first API and service-layer smoke tests are working.

---

## 3. Runtime Configuration

### Django settings modules

Development:
```bash
export DJANGO_SETTINGS_MODULE=config.settings.development
```

Production:
```bash
export DJANGO_SETTINGS_MODULE=config.settings.production
```

### Main environment variables

```bash
SECRET_KEY=change-me
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
MONGO_URI=mongodb://mongo:27017/
MONGO_DB_NAME=service_be_python
REDIS_URL=redis://redis:6379/0
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/1
```

Explanation:
- `MONGO_URI` enables the official MongoDB backend configuration.
- `REDIS_URL` enables Redis-backed cache and sessions.
- Celery uses Redis for broker and result state.

---

## 4. How to Run the Project

### Option A: Run locally without Docker

1. Create the env file:
```bash
cp .env.example .env
```

2. Install development dependencies:
```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python -m pip install -r requirements/development.txt
```

3. Start the API server:
```bash
/Users/sahanravindu/Documents/PythonProj/OythonBackendWithDJango/service_be_python/.venv/bin/python manage.py runserver
```

4. Start the Celery worker in a second terminal:
```bash
celery -A config worker -l info
```

Explanation:
- This mode is useful for fast local iteration.
- If MongoDB and Redis are not running, the health endpoint will still boot and report those dependencies as unconfigured or unreachable.

### Option B: Run with Docker Compose

Command:
```bash
docker compose up --build
```

Explanation:
- Starts Django, Celery, MongoDB, and Redis together.
- Uses the `.env` file for configuration.

---

## 5. Available Endpoints

Swagger UI:
```text
http://127.0.0.1:8000/api/docs/swagger/
```

ReDoc:
```text
http://127.0.0.1:8000/api/docs/redoc/
```

OpenAPI schema:
```text
http://127.0.0.1:8000/api/schema/
```

Health check:
```text
http://127.0.0.1:8000/api/v1/health/
```

JWT token endpoints:
```text
POST http://127.0.0.1:8000/api/v1/auth/token/
POST http://127.0.0.1:8000/api/v1/auth/token/refresh/
```

---

## 6. Validation Commands

Run Django checks:
```bash
python manage.py check
```

Run tests:
```bash
python -m pytest -q
```

Create a superuser:
```bash
python manage.py createsuperuser
```

Explanation:
- Use `check` after settings changes.
- Use `pytest` after API or service-layer changes.
- Use `createsuperuser` when admin access is needed.

---

## 7. Notes and Constraints

- The scaffold is production-oriented, but domain-specific endpoints have not been implemented yet.
- The current health endpoint is intentionally simple and serves as the baseline integration example.
- MongoDB is the intended primary backend, but local SQLite fallback is retained so the project can still boot before infra is available.
- Redis-backed cache, session, and Celery settings are already wired, but they require a reachable Redis instance to become active.

---

## 8. Recommended Next Build Steps

1. Add your first domain model and matching serializer, service, and API endpoints.
2. Add user registration and protected resource flows on top of JWT auth.
3. Add repository-style query helpers or dedicated service modules if the domain grows beyond one service file.
4. Add CI commands for `manage.py check` and `pytest` once the repo moves into automated delivery.
