from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import numpy as np
import yfinance as yf
from typing import Dict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StockItem(BaseModel):
    ticker: str
    name: str
    avg_price: float
    amount: float

portfolio_db: Dict[str, dict] = {
    "NVDA": {"ticker": "NVDA", "name": "엔비디아", "avg_price": 105.00, "amount": 50},
    "TSLA": {"ticker": "TSLA", "name": "테슬라", "avg_price": 170.00, "amount": 20},
}

def calculate_indicators(data):
    if not data: return []
    df = pd.DataFrame(data)
    if len(df) < 2: return df.fillna(0).to_dict(orient='records')
    
    df['sma5'] = df['close'].rolling(window=5, min_periods=1).mean()
    df['sma20'] = df['close'].rolling(window=20, min_periods=1).mean()
    
    try:
        x = np.arange(len(df))
        poly = np.polyfit(x, df['close'], 1)
        trend_center = np.polyval(poly, x)
        channel_width = df['close'].std() * 1.5
        df['trend_high'] = trend_center + channel_width
        df['trend_low'] = trend_center - channel_width
    except:
        df['trend_high'] = df['close']
        df['trend_low'] = df['close']
        
    return df.fillna(0).to_dict(orient='records')

@app.get("/api/history/{ticker}")
def get_history(ticker: str, timeframe: str = "day"):
    try:
        if timeframe == "minute": 
            period, interval, date_fmt = "5d", "15m", "%m-%d %H:%M"
        elif timeframe == "week": 
            period, interval, date_fmt = "2y", "1wk", "%Y-%m-%d"
        elif timeframe == "month": 
            period, interval, date_fmt = "5y", "1mo", "%Y-%m"
        else: 
            period, interval, date_fmt = "6mo", "1d", "%Y-%m-%d"
        
        stock = yf.Ticker(ticker)
        df = stock.history(period=period, interval=interval)
        
        if df.empty:
            return {"status": "error", "ticker": ticker, "candles": []}
            
        raw_data = [
            {
                "date": d.strftime(date_fmt), 
                "open": float(r['Open']), 
                "high": float(r['High']), 
                "low": float(r['Low']), 
                "close": float(r['Close'])
            } for d, r in df.iterrows()
        ]
        return {"status": "success", "ticker": ticker, "candles": calculate_indicators(raw_data)}
    except Exception as e:
        print(f"Error fetching data: {e}")
        return {"status": "error", "ticker": ticker, "candles": []}

@app.get("/api/my-stocks")
def get_my_stocks():
    try: 
        krw_rate = float(yf.Ticker("USDKRW=X").history(period="1d")['Close'].iloc[-1])
    except: 
        krw_rate = 1450.0 
        
    stocks = []
    for ticker, data in portfolio_db.items():
        try: 
            cur = float(yf.Ticker(ticker).history(period="1d")['Close'].iloc[-1])
        except: 
            cur = data["avg_price"]
        stocks.append({**data, "current_price": cur})
        
    return {"exchange_rate": krw_rate, "portfolio": stocks}

@app.post("/api/my-stocks")
def add_or_update_stock(item: StockItem):
    portfolio_db[item.ticker.upper()] = item.dict()
    return {"status": "success"}

@app.delete("/api/my-stocks/{ticker}")
def delete_stock(ticker: str):
    if ticker.upper() in portfolio_db: 
        del portfolio_db[ticker.upper()]
    return {"status": "success"}