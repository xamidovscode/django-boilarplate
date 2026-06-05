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

This starts PostgreSQL, Redis and the Django app (gunicorn). The host port is
controlled by `WEB_PORT` in `.env` (default `8000`); inside the container the app
always listens on `8000`.

## Production deployment (VPS)

The `web` service in `docker-compose.yml` forces production settings
(`DJANGO_SETTINGS_MODULE=config.settings.prod`, `DEBUG=0`, `DEMO_VERSION=0`) and
talks to the bundled `db` / `redis` services — so a single `.env` works for both
local and prod.

1. **Install Docker** (Docker Engine + Compose plugin) on the VPS.
2. **Clone the repo** and create the production `.env`:
   ```bash
   cp .env.example .env
   ```
3. **Edit `.env`** — at minimum:
   - `SECRET_KEY` — generate a strong one:
     `python -c "import secrets; print(secrets.token_urlsafe(50))"`
   - `POSTGRES_PASSWORD` — a strong DB password
   - `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `CORS_ALLOWED_ORIGINS` — your domains
   - `WEB_PORT` — host port the app binds to (e.g. `8000`, then reverse-proxy it)
4. **Build & start**:
   ```bash
   docker compose up -d --build
   ```
   The entrypoint runs `migrate` and `collectstatic` automatically. Static files
   are served by WhiteNoise.
5. **Create an admin user**:
   ```bash
   docker compose exec web python manage.py createsuperuser
   ```
6. **Verify**: `curl http://localhost:${WEB_PORT}/health/` → `{"status": "ok"}`.

### Reverse proxy & HTTPS

Run Nginx (host or container) in front of `WEB_PORT`, terminate TLS there, and
forward `X-Forwarded-Proto`. Prod settings already trust that header. Once HTTPS
is live, harden via `.env`:

```env
SECURE_SSL_REDIRECT=1
SECURE_HSTS_SECONDS=31536000
```

### Useful commands

```bash
docker compose logs -f web        # tail app logs
docker compose ps                 # service status (incl. healthcheck)
docker compose pull && \
  docker compose up -d --build    # update & redeploy
```

## Using as a template

1. Rename the project metadata in `pyproject.toml`.
2. Add your own apps under `apps/` and register them in `config/settings/base.py` (`CUSTOM_APPS`).
3. Wire their URLs in `apps/api_v1.py`.