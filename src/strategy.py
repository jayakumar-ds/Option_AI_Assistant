def basic_strategy(nifty_price, trend):
    trend = trend.upper()
    strike_gap = 50

    atm_strike = round(nifty_price / strike_gap) * strike_gap

    if trend == "UP":
        return {
            "type": "CE",
            "strike": atm_strike,
            "entry": f"Buy above {atm_strike}",
            "sl": f"{atm_strike - 30}",
            "target": f"{atm_strike + 60}",
            "reason": "Market is bullish, higher highs forming"
        }

    elif trend == "DOWN":
        return {
            "type": "PE",
            "strike": atm_strike,
            "entry": f"Buy below {atm_strike}",
            "sl": f"{atm_strike + 30}",
            "target": f"{atm_strike - 60}",
            "reason": "Market is bearish, lower lows forming"
        }

    elif trend == "SIDEWAYS":
        return {
            "type": "NO TRADE",
            "reason": "Low momentum, avoid trading"
        }

    else:
        return {
            "type": "NO TRADE",
            "reason": f"Invalid trend input: {trend}"
        }