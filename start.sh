#!/usr/bin/env bash
set -e

# Allow custom port via $PORT (App Runner sets it)
: "${PORT:=8000}"

python manage.py migrate --noinput
python manage.py collectstatic --noinput

# Gunicorn
exec gunicorn projectv2.wsgi:application --bind 0.0.0.0:${PORT} --workers 3 --timeout 120
