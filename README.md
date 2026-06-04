# Django Template

A ready-to-use Django + Django REST Framework starter template managed with [uv](https://docs.astral.sh/uv/).

## Features

- **Django 6 + DRF** with a clean `config/` layout (split `settings/` and `urls/` for `base` / `local` / `prod`).
- **Custom user model** (`apps.users`) with JWT auth (SimpleJWT), login & profile endpoints, and a `Role` model.
- **Reusable mixins** (`apps.common`): `TimeStamp` and soft-delete `DeleteMixin`.
- **API schema & docs** via drf-spectacular (`/schema/`, `/docs/`).
- **PostgreSQL**, **Redis cache**, **CORS**, **django-filter** preconfigured.
- **django-silk** profiling in local development (dev dependency only).
- **Docker** + **docker-compose** with uv-based image build.

## Project layout

```
apps/
  common/   # abstract base models (TimeStamp, DeleteMixin)
  users/    # custom user model, roles, JWT auth
  api_v1.py # v1 API url includes
config/
  settings/ # base.py, local.py, prod.py
  urls/     # base.py, local.py, prod.py
utils/      # shared helpers (custom exceptions)
```

## Getting started

### 1. Install dependencies

```bash
uv sync
```

### 2. Configure environment

```bash
cp .env.example .env
# then edit .env (SECRET_KEY, database credentials, ...)
```

### 3. Run migrations & start the server

```bash
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

The API is available under `/api/v1/`, the admin under `/admin/`, and interactive docs under `/docs/`.

## Common commands

```bash
uv run python manage.py <command>   # any manage.py command
uv add <package>                    # add a runtime dependency
uv add --dev <package>              # add a dev dependency
uv sync                             # sync the environment with uv.lock
```

## Docker

```bash
docker compose up --build
```

This starts PostgreSQL, Redis and the Django app (gunicorn) on port `8000`.

## Using as a template

1. Rename the project metadata in `pyproject.toml`.
2. Add your own apps under `apps/` and register them in `config/settings/base.py` (`CUSTOM_APPS`).
3. Wire their URLs in `apps/api_v1.py`.