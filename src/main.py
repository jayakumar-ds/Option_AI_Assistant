from src.strategy import basic_strategy
from src.ai_engine import explain_trade

def main():
    nifty_price = 22500
    trend = "UP"

    trade = basic_strategy(nifty_price, trend)
    explanation = explain_trade(trade)

    print("Trade Suggestion:", trade)
    print("\nAI Explanation:\n", explanation)

if __name__ == "__main__":
    main()


# To run the application, use the command:
# uv run python -m src.main