from portfolio.services.gemini_service import model

def summarize_news(news_items):

    news_text = ""

    for news in news_items:

        news_text += f"""
        Title: {news['title']}
        Summary: {news['summary']}
        """

    prompt = f"""
    Analyze the following financial news.

    Give:

    1. Market Sentiment (Bullish/Bearish/Neutral)
    2. Top Key Events
    3. Impact on Investors
    4. Short Summary

    News:
    {news_text}
    """

    response = model.generate_content(prompt)

    return response.text