import google.generativeai as genai
from django.conf import settings

genai.configure(
    api_key=settings.GEMINI_API_KEY
)

model = genai.GenerativeModel("models/gemini-2.5-flash")


def get_portfolio_advice(portfolio_data):

    prompt = f"""
    You are a professional financial advisor.

    Analyze the portfolio below.

    Portfolio:

    {portfolio_data}

    Provide:

    1. Risk Score (0-100)
    2. Risk Level (Low/Medium/High)
    3. Diversification Analysis
    4. Sector Allocation
    5. Buy/Hold/Sell Recommendations
    6. Top Risks
    7. Improvement Suggestions
    8. Overall Summary

    Format the response using clear headings.
    """
    response = model.generate_content(
        prompt
    )

    return response.text