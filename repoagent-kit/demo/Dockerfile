FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
ARG GH_USER
RUN pip install --no-cache-dir gunicorn "django @ git+https://github.com/${GH_USER}/django@feature/query-budget"
WORKDIR /app
COPY app.py .
RUN useradd -m web
USER web
CMD ["sh", "-c", "gunicorn app:application --bind 0.0.0.0:${PORT:-8000}"]
