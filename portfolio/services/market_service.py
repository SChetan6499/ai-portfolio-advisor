# portfolio/services/market_service.py

import yfinance as yf


def get_current_price(yahoo_symbol):

    try:

        ticker = yf.Ticker(yahoo_symbol)

        data = ticker.history(period="1d")

        if data.empty:
            return None

        return round(
            float(data["Close"].iloc[-1]),
            2,
        )

    except Exception:
        return None