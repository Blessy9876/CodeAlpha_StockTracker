stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 130,
    "MSFT": 310
}

total = 0
portfolio = {}

while True:
    stock = input("Enter stock symbol (AAPL/TSLA/... or 'done'): ").upper()
    if stock == "DONE":
        break
    if stock in stock_prices:
        qty = int(input(f"Enter quantity of {stock}: "))
        portfolio[stock] = qty
        total += qty * stock_prices[stock]
    else:
        print("Stock not found.")

# Output result
print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    print(f"{stock} - Qty: {qty}, Price: {stock_prices[stock]}, Value: {qty * stock_prices[stock]}")
print(f"Total Investment: ${total}")

# Optional: Save to file
with open("portfolio_summary.txt", "w") as f:
    for stock, qty in portfolio.items():
        f.write(f"{stock}: {qty} x {stock_prices[stock]} = {qty * stock_prices[stock]}\n")
    f.write(f"Total Investment: ${total}")
