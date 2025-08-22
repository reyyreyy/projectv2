from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import HttpRequest
from .forms import RegisterForm

def root(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    return redirect("accounts:login")

def login_view(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    ctx = {}
    if request.method == "POST":
        u = request.POST.get("username")
        p = request.POST.get("password")
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect("accounts:dashboard")
        ctx["error"] = "Invalid credentials"
    return render(request, "accounts/login.html", ctx)

def logout_view(request: HttpRequest):
    logout(request)
    return redirect("accounts:login")

def register_view(request: HttpRequest):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            login(request, user)
            return redirect("accounts:dashboard")
    else:
        form = RegisterForm()
    return render(request, "accounts/register.html", {"form": form})

@login_required
def dashboard(request: HttpRequest):
    return render(request, "accounts/dashboard.html")

@login_required
def student_dashboard(request: HttpRequest):
    return render(request, "accounts/student_dashboard.html")
