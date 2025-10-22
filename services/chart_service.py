import requests
import os
from dotenv import load_dotenv
from fastapi.responses import JSONResponse

load_dotenv()
TWELVE_API_KEY = os.getenv("TWELVE_API_KEY")

def generate_stock_chart(ticker: str, days: int = 30):

    try:
        url = "https://api.twelvedata.com/time_series"
        params = {
            "symbol": ticker.upper(),
            "interval": "1day",
            "apikey": TWELVE_API_KEY,
            "outputsize": days
        }
        r = requests.get(url, params=params, timeout=10)
        data = r.json()

        if "values" not in data or not data["values"]:
            return JSONResponse(content={"error": f"No data available for {ticker.upper()}"}, status_code=404)

        values = data["values"][::-1]
        dates = [v["datetime"] for v in values]
        prices = [float(v["close"]) for v in values]

        return JSONResponse(content={"dates": dates, "prices": prices, "ticker": ticker.upper()})

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
