
from functools import wraps

from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

from .forms import RegistrationForm
from .models import UserProfile


# Admin permission decorator
def admin_required(view_func):

    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):

        profile = UserProfile.objects.filter(
            user=request.user
        ).first()

        if profile is None or profile.role != "admin":
            return redirect("predictor:predict")

        return view_func(request, *args, **kwargs)

    return wrapper


# Student registration
def register_view(request):

    if request.method == "POST":

        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            UserProfile.objects.create(
                user=user,
                role="student"
            )

            login(request, user)

            return redirect("predictor:predict")

    else:
        form = RegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form
        }
    )


# User login
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("predictor:predict")

        else:
            error = "Invalid username or password."

            return render(
                request,
                "accounts/login.html",
                {
                    "error": error
                }
            )

    return render(
        request,
        "accounts/login.html"
    )


# User logout
@require_POST
def logout_view(request):

    logout(request)

    return redirect("accounts:login")


# Admin dashboard
@admin_required
def admin_dashboard(request):

    return render(
        request,
        "accounts/admin_dashboard.html"
    )
