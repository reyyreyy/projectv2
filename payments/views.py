import os, json
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse, HttpRequest, HttpResponseBadRequest
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from accounts.stripe_utils import get_stripe

@login_required
def checkout(request: HttpRequest):
    if request.method == "POST":
        stripe = get_stripe()
        price_id = os.getenv("STRIPE_PRICE_ID")
        success_url = request.build_absolute_uri("/payments/success/")
        cancel_url  = request.build_absolute_uri("/payments/cancel/")
        try:
            if price_id:
                session = stripe.checkout.Session.create(
                    mode="payment",
                    line_items=[{"price": price_id, "quantity": 1}],
                    success_url=success_url,
                    cancel_url=cancel_url,
                )
            else:
                # Fallback ad-hoc product (10.00 USD) if no price id set
                session = stripe.checkout.Session.create(
                    mode="payment",
                    line_items=[{
                        "price_data": {
                            "currency": "usd",
                            "product_data": {"name": "Course Access"},
                            "unit_amount": 1000,
                        },
                        "quantity": 1
                    }],
                    success_url=success_url,
                    cancel_url=cancel_url,
                )
            return redirect(session.url, permanent=False)
        except Exception as e:
            return HttpResponse(f"Stripe error: {e}", status=500)
    return render(request, "payments/checkout.html")

@login_required
def success(request: HttpRequest):
    return render(request, "payments/success.html")

@login_required
def cancel(request: HttpRequest):
    return render(request, "payments/cancel.html")

@csrf_exempt
def webhook(request: HttpRequest):
    # Minimal webhook endpoint, verifies signature if provided
    payload = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE")
    wh_secret = os.getenv("STRIPE_WEBHOOK_SECRET")
    stripe = get_stripe()
    event = None
    if wh_secret and sig_header:
        try:
            event = stripe.Webhook.construct_event(
                payload=payload, sig_header=sig_header, secret=wh_secret
            )
        except Exception as e:
            return HttpResponseBadRequest(f"Webhook signature verification failed: {e}")
    else:
        try:
            event = json.loads(payload.decode("utf-8"))
        except Exception:
            return HttpResponseBadRequest("Invalid payload")

    # Handle a couple of common events (no-op demo)
    if event and isinstance(event, dict):
        t = event.get("type")
        # You can update user access/entitlements here
    return HttpResponse(status=200)
