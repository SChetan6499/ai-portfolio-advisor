import yfinance as yf


class MarketService:

    @staticmethod
    def get_stock_data(symbol):

        try:

            ticker = yf.Ticker(symbol)

            info = ticker.fast_info

            return {
                "current_price": info.get("lastPrice"),
                "previous_close": info.get("previousClose"),
                "currency": info.get("currency"),
            }

        except Exception:

            return None