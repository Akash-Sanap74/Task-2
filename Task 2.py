# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 300
}

total_investment = 0
portfolio = {}

print(" Welcome to Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' to finish.\n")

while True:
    stock_name = input("Enter stock name: ").upper()
    
    if stock_name == "DONE":
        break
    
    if stock_name not in stock_prices:
        print("Stock not available in price list.")
        continue
    
    quantity = int(input("Enter quantity: "))
    
    # Calculate investment
    investment = stock_prices[stock_name] * quantity
    total_investment += investment
    
    portfolio[stock_name] = quantity
    
    print(f"Added {quantity} shares of {stock_name}")
    print(f"Current Total Investment: ${total_investment}\n")

print("\n Final Portfolio Summary")
for stock, qty in portfolio.items():
    print(f"{stock} - {qty} shares - ${stock_prices[stock] * qty}")

print(f"\n Total Investment Value: ${total_investment}")

# Optional: Save to file
save_option = input("\nDo you want to save to file? (yes/no): ").lower()

if save_option == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock} - {qty} shares - ${stock_prices[stock] * qty}\n")
        file.write(f"\nTotal Investment: ${total_investment}")
    
    print("Portfolio saved to portfolio.txt")