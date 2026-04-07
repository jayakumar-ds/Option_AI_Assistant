from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_trade(trade):
    prompt = f"""
    You are an options trading expert.

    Explain this trade in simple terms:

    {trade}
    Provide a clear rationale for why this trade is recommended, including the market conditions and technical 
    indicators that support it. Also, mention any potential risks or considerations that a trader should be aware 
    of when executing this trade.

    answer in 3-4 sentences maximum.
    with simple language and no technical jargon. Make it easy for a beginner to understand the reasoning behind this trade suggestion.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content