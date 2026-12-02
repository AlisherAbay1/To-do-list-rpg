FROM python:3.12-slim
RUN useradd -M -s /usr/sbin/nologin -u 10001 app
COPY --from=ghcr.io/astral-sh/uv:0.11.14 /uv /uvx /bin/
WORKDIR /todo_rpg
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project --no-cache
COPY src/ ./src/
COPY alembic/ ./alembic/
COPY alembic.ini .
COPY config.toml .
RUN uv sync --locked --no-dev --no-cache
EXPOSE 8000
USER app
CMD ["uv", "run", "--no-sync", "--no-cache", "uvicorn", "todo_rpg.main:app", "--host", "0.0.0.0", "--port", "8000"]