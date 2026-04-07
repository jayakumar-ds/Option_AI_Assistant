# src/api.py

from fastapi import FastAPI
from src.strategy import basic_strategy
from src.ai_engine import explain_trade

app = FastAPI()
@app.get("/")
def home():
    return {"message": "Option AI Assistant Running 🚀"}

@app.get("/trade")
def get_trade(nifty_price: float, trend: str):
    trade = basic_strategy(nifty_price, trend)
    explanation = explain_trade(trade)

    return {
        "trade": trade,
        "explanation": explanation
    }


# To run the API, use the command:
# uv run uvicorn src.api:app --reload
# 1. Swagger UI (BEST) Open this 👇  http://127.0.0.1:8000/docs

 




