import os
import stripe

def get_stripe():
    key = os.getenv("STRIPE_SECRET_KEY")
    if not key:
        raise RuntimeError("STRIPE_SECRET_KEY env var is missing")
    stripe.api_key = key
    return stripe
