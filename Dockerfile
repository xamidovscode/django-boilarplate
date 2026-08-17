FROM python:3.12-slim

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/app/.venv/bin:$PATH"

# uv'ni PyPI'dan o'rnatamiz (ghcr.io ga bog'liq emas)
RUN pip install --no-cache-dir uv

# Install dependencies (prod only, without dev group) in a cached layer
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

# Application code (Django loyihasi repo ildizida emas, app/ ichida joylashgan)
COPY app/ .
COPY docker-entrypoint.sh ./

# Entrypoint executable + non-root user
RUN chmod +x docker-entrypoint.sh \
    && useradd --create-home --uid 1000 appuser \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

# Konteyner sog'ligini /health/ endpoint orqali tekshiramiz (curl kerak emas).
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request,sys; sys.exit(0) if urllib.request.urlopen('http://127.0.0.1:8000/health/').status==200 else sys.exit(1)"

ENTRYPOINT ["./docker-entrypoint.sh"]
# Shell-form: GUNICORN_WORKERS env'i kengaytiriladi (default 3).
CMD gunicorn config.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers ${GUNICORN_WORKERS:-3} \
    --timeout ${GUNICORN_TIMEOUT:-60} \
    --access-logfile - \
    --error-logfile -

