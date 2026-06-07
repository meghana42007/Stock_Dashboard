from dashboard import show_stock_details, plot_stock_chart

def main():
    print("===================================")
    print("     STOCK MARKET DASHBOARD")
    print("===================================\n")

    while True:
        print("\nOptions:")
        print("1. View Stock Details")
        print("2. View Stock Chart")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            ticker = input("Enter stock ticker (e.g., AAPL, TSLA, INFY.NS): ")
            show_stock_details(ticker)

        elif choice == "2":
            ticker = input("Enter stock ticker: ")
            plot_stock_chart(ticker)

        elif choice == "3":
            print("Exiting Dashboard...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()