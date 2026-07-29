stock_prices = {
    "AAPL" : 190,
    "GOOGL": 150,
    "TSLA" : 260,
    "MSFT" : 300

}

portfolio = {}

total_investment = 0 

n = int(input("How many stocks do you want to add to your portfolio? "))

for i in range(n):
    stock = input("\n Enter stock symbol (AAPL, TSLA, GOOGL, MSFT): ")
    quantity = int(input("Enter your quantity:"))

    if stock in stock_prices:
            portfolio[stock] = quantity

    else:
          print("Stock not found in market.")


print("\n------- Portfolio Summary -------")

for stock, quantity in portfolio.items():
      value = stock_prices[stock] * quantity 
      total_investment += value
      print(f"{stock}: {quantity} shares × ${stock_prices[stock]:.2f} = ${value:.2f}")


print(f"\nTotal investment value = ${total_investment:.2f}")


with open("portfolio_summary.txt", "w") as file:
      file.write("portfolio summary\n")

      for stock, quantity in portfolio.items():
            value = stock_prices[stock] * quantity
            file.write(f"{stock}: {quantity} shares = ${value:.2f}\n")
      file.write(f"\nTotal Investment Value = ${total_investment:.2f}\n")


print(f"\n Portfolio summary has been saved to 'portfolio_summary.txt' file.")