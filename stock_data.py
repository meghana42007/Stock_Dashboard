import yfinance as yf

# This module handles all stock data fetching operations

def get_stock_info(ticker: str):
    """
    Fetch basic stock information like:
    - Company name
    - Current price
    - Day high/low
    - Volume
    """
    stock = yf.Ticker(ticker)

    info = stock.info

    data = {
        "name": info.get("longName", "N/A"),
        "current_price": info.get("currentPrice", "N/A"),
        "day_high": info.get("dayHigh", "N/A"),
        "day_low": info.get("dayLow", "N/A"),
        "volume": info.get("volume", "N/A")
    }

    return data


def get_historical_data(ticker: str, period="1mo"):
    """
    Fetch historical stock data for chart plotting
    """
    stock = yf.Ticker(ticker)
    hist = stock.history(period=period)
    return hist