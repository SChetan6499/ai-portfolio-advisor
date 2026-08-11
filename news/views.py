from django.shortcuts import render

from .services.news_service import (
    get_market_news
)

from .services.gemini_news import (
    summarize_news
)

def news_home(request):

    news_items = get_market_news()

    ai_summary = summarize_news(
        news_items
    )

    return render(
        request,
        "news/news_home.html",
        {
            "news_items": news_items,
            "ai_summary": ai_summary,
        },
    )