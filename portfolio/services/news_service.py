import yfinance as yf


def get_stock_news(symbol):

    try:

        stock = yf.Ticker(symbol)

        news = stock.news

        return news[:5]

    except Exception:

        return []