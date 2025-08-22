from django.http import JsonResponse, HttpResponse
from django.contrib.auth.decorators import login_required

def healthz(request):
    return JsonResponse({"status":"ok"})

@login_required
def home(request):
    return HttpResponse("Welcome to ProjectV2")
