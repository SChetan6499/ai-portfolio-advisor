from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from decimal import Decimal
from .forms import HoldingForm
from .models import Holding
from portfolio.services.market_service import get_current_price
from .services.ai_advisor import generate_advice
from .services.gemini_service import get_portfolio_advice
import markdown
from .services.news_service import get_stock_news

@login_required
def portfolio_list(request):

    holdings = Holding.objects.filter(
        user=request.user
    ).select_related(
        "stock",
        "stock__sector",
    )

    total_portfolio_value = 0
    total_investment = 0
    total_profit_loss = 0

    for holding in holdings:

        current_price = get_current_price(
            holding.stock.yahoo_symbol
        )

        investment = (
            holding.buy_price *
            holding.quantity
        )

        holding.investment = investment

        if current_price:

            current_price = Decimal(str(current_price))

            holding.current_price = current_price

            holding.market_value = (
                current_price * holding.quantity
            )

            total_portfolio_value += (
                holding.market_value
            )

        else:

            holding.current_price = 0

            holding.market_value = 0

        profit_loss = (
            holding.market_value -
            investment
        )

        holding.profit_loss = profit_loss

        total_portfolio_value += holding.market_value
        total_investment += investment
        total_profit_loss += profit_loss

    if total_investment > 0:

        return_percent = (
            total_profit_loss /
            total_investment
        ) * 100

    else:

        return_percent = 0

    return render(
        request,
        "portfolio/portfolio_list.html",
        {
            "holdings": holdings,
            "total_portfolio_value": total_portfolio_value,
            "total_investment": total_investment,
            "total_profit_loss": total_profit_loss,
            "return_percent": return_percent,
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
            "form": form,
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

        form = HoldingForm(
            instance=holding
        )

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

        return redirect(
            "portfolio_list"
        )

    return render(
        request,
        "portfolio/delete_holding.html",
        {
            "holding": holding,
        },
    )
    
@login_required
def ai_advisor(request):

    holdings = Holding.objects.filter(
        user=request.user
    ).select_related(
        "stock",
        "stock__sector",
    )

    portfolio_data = []

    for holding in holdings:

        portfolio_data.append(
            {
                "ticker": holding.stock.ticker,
                "company": holding.stock.company_name,
                "sector": (
                    holding.stock.sector.name
                    if holding.stock.sector
                    else "Unknown"
                ),
                "quantity": holding.quantity,
            }
        )

    ai_response = get_portfolio_advice(
        portfolio_data
    )
    
    formatted_response = markdown.markdown(
    ai_response,
    extensions=["extra"]
)
    # print("=" * 50)
    # print(ai_response)
    # print("=" * 50)

    return render(
        request,
        "portfolio/ai_advisor.html",
        {
            "ai_response": formatted_response,
        }
    )
    
@login_required
def portfolio_news(request):

    holdings = Holding.objects.filter(
        user=request.user
    ).select_related("stock")

    all_news = []

    for holding in holdings:

        symbol = holding.stock.yahoo_symbol

        if symbol:

            news_items = get_stock_news(symbol)

            for item in news_items:

                all_news.append(
                    {
                        "ticker": holding.stock.ticker,
                        "title": item.get("title"),
                        "link": item.get("link"),
                    }
                )

    return render(
        request,
        "portfolio/news.html",
        {
            "news_list": all_news,
        },
    )