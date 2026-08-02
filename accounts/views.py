from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import UserRegisterForm


def home(request):
    return render(request, "home.html")


def register(request):

    if request.method == "POST":

        form = UserRegisterForm(request.POST)

        if form.is_valid():

            form.save()

            username = form.cleaned_data.get("username")

            messages.success(
                request,
                f"Account created successfully for {username}."
            )

            return redirect("login")

    else:

        form = UserRegisterForm()

    return render(
        request,
        "registration/register.html",
        {"form": form}
    )


@login_required
def dashboard(request):

    return render(
        request,
        "dashboard/dashboard.html"
    )