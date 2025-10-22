from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.models.finbert_loader import load_finbert
from app.services.market_service import get_stock_return
from app.services.chart_service import generate_stock_chart

app = FastAPI(title="Financial Sentiment Analyzer")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

finbert = load_finbert()

class NewsItem(BaseModel):
    headline: str

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyze")
async def analyze_sentiment(news: NewsItem):
    result = finbert(news.headline)
    return {
        "headline": news.headline,
        "sentiment": result[0]["label"],
        "confidence": round(result[0]["score"], 2)
    }

@app.get("/correlate/{ticker}")
async def correlate_sentiment_with_stock(ticker: str):
    change = get_stock_return(ticker, days=30)
    return {"ticker": ticker.upper(), "recent_return": change}

@app.get("/chart/{ticker}")
async def get_stock_chart(ticker: str, days: int = 30):
    return generate_stock_chart(ticker, days)