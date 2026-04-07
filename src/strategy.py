def basic_strategy(nifty_price, trend):
    strike_gap = 50

    if trend == "UP":
        strike = round(nifty_price / strike_gap) * strike_gap
        return {
            "type": "CE",
            "strike": strike,
            "entry": "Buy on small dip",
            "sl": "Previous swing low",
            "target": "1:2 RR"
        }

    elif trend == "DOWN":
        strike = round(nifty_price / strike_gap) * strike_gap
        return {
            "type": "PE",
            "strike": strike,
            "entry": "Buy on pullback",
            "sl": "Previous swing high",
            "target": "1:2 RR"
        }

    else:
        return {
            "type": "NO TRADE",
            "reason": "Market sideways"
        }