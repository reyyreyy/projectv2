# ProjectV2 (Django + Stripe + OpenAI)

## Local dev
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
# visit /register or /login then /dashboard
```

## Stripe
- Set `STRIPE_SECRET_KEY` and (optionally) `STRIPE_PRICE_ID` and `STRIPE_WEBHOOK_SECRET`.
- Start a checkout at `/payments/checkout/`.

## OpenAI (Chemistry generator)
- Set `OPENAI_API_KEY` then replace the placeholder generation block in `exercises/views.py` with your real logic.

## Docker
```bash
docker build -t projectv2 .
docker run -p 8000:8000 --env-file .env projectv2
```

## App Runner (AWS) – simplest production path
- Push this repo to GitHub.
- In AWS Console → App Runner → Create service.
  - Source: GitHub, select your repo/branch.
  - Deployment: Auto.
  - Build: Dockerfile.
  - Port: 8000.
  - Env vars:
    - DJANGO_SETTINGS_MODULE=projectv2.settings.prod
    - SECRET_KEY=your-strong-secret
    - DEBUG=0
    - ALLOWED_HOSTS=*
    - STRIPE_SECRET_KEY=...
    - STRIPE_PRICE_ID=price_xxx (optional)
    - STRIPE_WEBHOOK_SECRET=... (optional)
    - OPENAI_API_KEY=...
    - DATABASE_URL=postgres://... (optional; consider RDS)
  - App Runner will build and deploy automatically.

## Health check
- `/healthz` returns JSON `{ "status": "ok" }`.
