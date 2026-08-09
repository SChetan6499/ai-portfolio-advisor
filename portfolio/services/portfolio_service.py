from decimal import Decimal

from market.services import MarketService


class PortfolioService:

    @staticmethod
    def calculate_holding(holding):
        """
        Calculate live portfolio metrics for a single holding.
        """

        market_data = MarketService.get_stock_data(
            holding.stock.yahoo_symbol
        )

        if not market_data or market_data["current_price"] is None:
            return {
                "holding": holding,
                "current_price": None,
                "investment": holding.buy_price * holding.quantity,
                "current_value": None,
                "profit_loss": None,
                "return_percentage": None,
            }

        current_price = Decimal(str(market_data["current_price"]))

        investment = holding.buy_price * holding.quantity

        current_value = current_price * holding.quantity

        profit_loss = current_value - investment

        if investment > 0:
            return_percentage = (
                profit_loss / investment
            ) * Decimal("100")
        else:
            return_percentage = Decimal("0")

        return {
            "holding": holding,
            "current_price": current_price,
            "investment": investment,
            "current_value": current_value,
            "profit_loss": profit_loss,
            "return_percentage": round(return_percentage, 2),
        }