import requests
import os
from dotenv import load_dotenv
import time

load_dotenv()
TWELVE_API_KEY = os.getenv("TWELVE_API_KEY")

def get_stock_return(ticker: str, days: int = 30):

    try:
        url = "https://api.twelvedata.com/time_series"
        params = {
            "symbol": ticker.upper(),
            "interval": "1day",
            "apikey": TWELVE_API_KEY,
            "outputsize": days + 1
        }
        
        r = requests.get(url, params=params, timeout=10)
        data = r.json()

        if "values" not in data or not data["values"]:
            print(f"[WARN] No price data for {ticker}: {data}")

        values = data["values"][::-1]

        start_price = float(values[0]["close"])
        end_price = float(values[-1]["close"])
        change = (end_price - start_price) / start_price
        
        return round(change, 4)

    except Exception as e:
        print(f"[ERROR] get_stock_return failed for {ticker}: {e}")
        return None