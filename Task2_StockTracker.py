# Simple Stock Portfolio Tracker

stocks = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 300}
portfolio = {}

total = 0

print("Enter stock and quantity (type 'done' to finish)")

while True:
    name = input("Stock Name: ").upper()
    if name == "DONE":
        break
    qty = int(input("Quantity: "))
    
    if name in stocks:
        portfolio[name] = qty
        total += stocks[name] * qty
    else:
        print("Stock not found, skipping.")

print("\nYour Portfolio:")
for s, q in portfolio.items():
    print(f"{s} x {q} = {stocks[s]*q}")

print("Total Investment Value:", total)

# Save to file
with open("portfolio.txt", "w") as f:
    f.write(f"Total Investment: {total}")
