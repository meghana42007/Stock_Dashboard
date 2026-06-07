import matplotlib.pyplot as plt
from stock_data import get_stock_info, get_historical_data

# Function 1: Show stock details
def show_stock_details(ticker):
    data = get_stock_info(ticker)

    print("\n===== STOCK DETAILS =====")
    print(f"Company Name : {data['name']}")
    print(f"Current Price: {data['current_price']}")
    print(f"Day High     : {data['day_high']}")
    print(f"Day Low      : {data['day_low']}")
    print(f"Volume       : {data['volume']}")


# Function 2: Plot stock chart
def plot_stock_chart(ticker):
    data = get_historical_data(ticker)

    if data is None or data.empty:
        print("No data found for this ticker.")
        return

    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data["Close"], label="Close Price")

    plt.title(f"{ticker.upper()} Stock Price Chart")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.grid()
    plt.show()