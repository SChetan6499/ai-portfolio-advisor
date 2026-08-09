def generate_advice(holdings):

    advice = []

    for holding in holdings:

        ticker = holding.stock.ticker

        if ticker in ["TCS", "INFY"]:
            action = "BUY MORE"
            reason = "Strong fundamentals and stable growth"

        else:
            action = "HOLD"
            reason = "Monitor market conditions"

        advice.append(
            {
                "ticker": ticker,
                "action": action,
                "reason": reason,
            }
        )

    return advice