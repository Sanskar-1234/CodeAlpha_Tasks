# Stock Portfolio Tracker

# Step 1: Hardcoded stock prices
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 135
}

portfolio = {}
investment_details = {}
total_investment = 0

print("📈 Welcome to Stock Portfolio Tracker")
print("Available Stocks:")
for stock, price in STOCK_PRICES.items():
    print(f"{stock} : ₹{price}")

print("\nEnter stock details (type 'done' to finish)\n")

# Step 2: User input loop
while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in STOCK_PRICES:
        print("❌ Stock not available. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("❌ Quantity must be positive.")
            continue
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

# Step 3: Calculate investment
print("\n📊 Investment Summary")
print("-" * 30)

for stock, qty in portfolio.items():
    price = STOCK_PRICES[stock]
    investment = price * qty
    investment_details[stock] = investment
    total_investment += investment
    print(f"{stock} | Qty: {qty} | Value: ₹{investment}")

print("-" * 30)
print(f"💰 Total Investment: ₹{total_investment}")

# Step 4: Optional file saving
save = input("\nDo you want to save the result? (yes/no): ").lower()

if save == "yes":
    file_type = input("Choose file type (txt/csv): ").lower()

    if file_type == "txt":
        with open("portfolio.txt", "w" , encoding="utf-8") as file:
            for stock, value in investment_details.items():
                file.write(f"{stock} : Rs.{value}\n")
            file.write(f"Total Investment : ₹{total_investment}")
        print("✅ Saved to portfolio.txt")

    elif file_type == "csv":
        with open("portfolio.csv", "w") as file:
            file.write("Stock,Quantity,Investment\n")
            for stock, qty in portfolio.items():
                file.write(f"{stock},{qty},{investment_details[stock]}\n")
            file.write(f"Total,,{total_investment}")
        print("✅ Saved to portfolio.csv")

    else:
        print("❌ Invalid file type.")

print("\n📌 Thank you for using Stock Portfolio Tracker!")