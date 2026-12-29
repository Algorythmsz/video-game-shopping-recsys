# From the top of the repository: docker build -f deploy/Dockerfile -t game-recs .
FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1 PYTHONPATH=/app/src
WORKDIR /app

# Copy what rarely changes first, so the cache survives.
COPY requirements-api.txt .
RUN pip install --no-cache-dir -r requirements-api.txt

COPY src/gamerec/__init__.py src/gamerec/api.py src/gamerec/
COPY artifacts/recommendations.jsonl artifacts/

RUN useradd --create-home app
USER app

# Cloud Run sets PORT. Without exec, the stop signal (SIGTERM) does not reach uvicorn.
CMD ["sh", "-c", "exec uvicorn --factory gamerec.api:app_from_env --host 0.0.0.0 --port ${PORT:-8080}"]
