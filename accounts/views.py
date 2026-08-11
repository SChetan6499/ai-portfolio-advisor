from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import UserRegisterForm
from decimal import Decimal

from portfolio.models import Holding
from portfolio.services.market_service import get_current_price

from portfolio.models import Holding
from portfolio.services.market_service import get_current_price
from django.contrib.auth import logout
from django.shortcuts import redirect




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

    holdings = Holding.objects.filter(
        user=request.user
    ).select_related(
        "stock"
    )

    portfolio_value = Decimal("0")
    total_investment = Decimal("0")
    total_holdings = holdings.count()

    for holding in holdings:

        current_price = get_current_price(
            holding.stock.yahoo_symbol
        )

        if current_price:

            current_price = Decimal(str(current_price))

            market_value = (
                current_price *
                holding.quantity
            )

            investment = (
                holding.buy_price *
                holding.quantity
            )

            portfolio_value += market_value
            total_investment += investment

    todays_gain = portfolio_value - total_investment

    if total_holdings == 0:
        risk_level = "N/A"
    elif total_holdings <= 3:
        risk_level = "High"
    elif total_holdings <= 7:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return render(
        request,
        "dashboard/dashboard.html",
        {
            "portfolio_value": portfolio_value,
            "todays_gain": todays_gain,
            "total_holdings": total_holdings,
            "risk_level": risk_level,
        },
    )
    
    
def user_logout(request):
    logout(request)
    return redirect("login")