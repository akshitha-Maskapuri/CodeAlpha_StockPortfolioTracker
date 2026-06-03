# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "MSFT": 350,
    "AMZN": 170
}

total_value = 0

print("📈 Stock Portfolio Tracker")

while True:
    stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock] * quantity
        total_value += investment

        print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}")
    else:
        print("❌ Stock not found!")

print("\n📊 Total Portfolio Value: $", total_value)