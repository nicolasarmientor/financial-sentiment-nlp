# 💹 Financial Sentiment Analyzer  
A FastAPI-based web application that uses **FinBERT** to analyze the sentiment of financial news headlines and visualize correlated **stock performance trends** using live market data from **TwelveData API**.

---

## Features ⚙️
- **Financial Sentiment Analysis** powered by `ProsusAI/FinBERT` (via Hugging Face Transformers).
- **Live Market Data** retrieval and stock performance calculation through the TwelveData API.
- **Interactive Line Chart** built with Plotly for modern, dynamic stock visualization.
- **Responsive UI** featuring:
  - Modern gradient-based dark theme.
  - Button-like sentiment result boxes (Positive, Negative, Neutral).
  - Clear button to reset inputs and visuals instantly.
  - Integrated Plotly chart directly below the analysis results.

---

## Project Structure 📂
```
financial-sentiment-nlp/
│── static/
│   ├── favicon.png                 # App icon displayed in browser tab
│   └── style.css                   # Modern UI styling
│── templates/
│   └── index.html                  # Main front-end UI
│── models/
│   └── finbert_loader.py           # Loads FinBERT model
│── services/
│   ├── chart_service.py            # Generates stock charts using TwelveData
│   └── market_service.py           # Fetches and calculates stock return
│── .gitignore                      # Defines ignored files and folders
│── .env                            # Stores TwelveData API key
│── main.py                         # FastAPI app and routing
│── README.md                       # Project documentation
│── requirements.txt                # Project dependencies
│── LICENSE                         # Project license (MIT)
```

---

## Installation ⬇️
1. **Clone the repository**
   ```bash
   git clone https://github.com/nicolassarmientor/financial-sentiment-analyzer.git
   cd financial-sentiment-analyzer
2. **Set up your environment**
    ```
    python -m venv venv
    source venv/bin/activate        # Mac and Linux
    venv\Scripts\activate           # Windows
    ```
3. **Install dependencies**
    ```pip install -r requirements.txt```
4. **Set up API key in .env directory**
    ```TWELVE_API_KEY=your_api_key_here```
5. **Run the app**
    ```uvicorn app.main:app --reload```
6. **Open in browser**
    ```http://127.0.0.1:8000```

---

## Usage 🧠
1. Enter a financial headline (e.g. Tesla shares surge after record deliveries).
2. Enter a stock ticker (e.g. TSLA).
3. Click **Analyze** to:
    - Get the sentiment (Positive / Negative / Neutral).
    - View confidence and recent return.
    - Display a live stock chart of the last 30 days.

---

## Preview 🌇

![App Preview](static/app_preview.png)

---

## Tech Stack 💻
- Backend: FastAPI, Transformers
- Frontend: HTML, CSS, Plotly.js
- Data Source: TwelveData REST API
- Model: FinBERT (ProsusAI) for financial sentiment classification

---

## Development Notes 📝
- The FinBERT model was integrated via Hugging Face Transformers (`pipeline` API).
- TwelveData replaces `yfinance` to bypass rate limits and ensure fast stock retrieval.
- Plotly charts are embedded dynamically through JavaScript and render responsively.

---

## Credits ©
- Model: [ProsusAI/FinBERT](https://huggingface.co/ProsusAI/finbert)
- Stock Data: [TwelveData API](https://twelvedata.com/?utm_source=chatgpt.com)
- Charting: [Plotly.js](https://plotly.com/javascript/)
- Favicon: [Green Stock Icon](https://imgbin.com/png/gHvZnBub/computer-icons-finance-market-stock-png)

---

## License ⚖️
This project is licensed under the [MIT license](LICENSE). You are free to use, modify, and distribute this project, provided that the original license and copyright notice are included.