from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import HoldingForm
from .models import Holding
from .services.portfolio_service import PortfolioService

@login_required
def portfolio_list(request):

    holdings = Holding.objects.filter(
        user=request.user
    ).select_related(
        "stock",
        "stock__sector",
    )

    portfolio = []

    for holding in holdings:
        portfolio.append(
            PortfolioService.calculate_holding(
                holding
            )
        )

    return render(
        request,
        "portfolio/portfolio_list.html",
        {
            "portfolio": portfolio
        },
    )


@login_required
def add_holding(request):

    if request.method == "POST":

        form = HoldingForm(request.POST)

        if form.is_valid():

            holding = form.save(commit=False)

            holding.user = request.user

            holding.save()

            messages.success(
                request,
                "Holding added successfully."
            )

            return redirect("portfolio_list")

    else:

        form = HoldingForm()

    return render(
        request,
        "portfolio/add_holding.html",
        {
            "form": form
        },
    )


@login_required
def edit_holding(request, pk):

    holding = get_object_or_404(
        Holding,
        pk=pk,
        user=request.user,
    )

    if request.method == "POST":

        form = HoldingForm(
            request.POST,
            instance=holding,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Holding updated successfully."
            )

            return redirect("portfolio_list")

    else:

        form = HoldingForm(instance=holding)

    return render(
        request,
        "portfolio/add_holding.html",
        {
            "form": form,
            "is_edit": True,
        },
    )


@login_required
def delete_holding(request, pk):

    holding = get_object_or_404(
        Holding,
        pk=pk,
        user=request.user,
    )

    if request.method == "POST":

        holding.delete()

        messages.success(
            request,
            "Holding deleted successfully."
        )

        return redirect("portfolio_list")

    return render(
        request,
        "portfolio/delete_holding.html",
        {
            "holding": holding
        },
    )