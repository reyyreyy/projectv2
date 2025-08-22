from django.contrib import admin
from django.urls import path, include
from accounts.views import root

urlpatterns = [
    path("", root),  # redirect to /login or /dashboard
    path("admin/", admin.site.urls),
    path("", include("accounts.urls")),
    path("payments/", include("payments.urls")),
    path("exercises/", include("exercises.urls")),
    path("", include("core.urls")),
]
