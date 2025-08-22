# App Runner-friendly Dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1

# System deps
RUN apt-get update && apt-get install -y --no-install-recommends     build-essential curl && rm -rf /var/lib/apt/lists/*

# Workdir
WORKDIR /app

# Dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Project
COPY . .

# Static files folder
RUN mkdir -p /app/staticfiles

# Default Django settings for container
ENV DJANGO_SETTINGS_MODULE=projectv2.settings.prod

# Port (App Runner can override PORT; default 8000)
ENV PORT=8000

# Entrypoint
RUN chmod +x ./start.sh
CMD ["./start.sh"]
