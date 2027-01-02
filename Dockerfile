# Stage 1: Install application dependencies
FROM python:3.12.8-slim AS builder

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:0.9.26 /uv /uvx /bin/

ENV UV_PYTHON_DOWNLOADS=never

COPY pyproject.toml uv.lock .python-version ./

RUN uv sync --locked --no-dev --no-install-project


# Stage 2: Create runtime image
FROM python:3.12.8-slim AS runtime

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:$PATH"

COPY --from=builder /app/.venv /app/.venv

COPY app/ ./app/
COPY alembic/ ./alembic/
COPY alembic.ini ./

RUN groupadd --system bookly \
    && useradd --system --gid bookly --no-create-home bookly

USER bookly

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]