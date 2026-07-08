# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 450
}

# Ask user how many different stocks they own
num_stocks = int(input("How many different stocks do you have? "))

# Variable to store total investment
total_investment = 0

# Repeat for each stock
for i in range(num_stocks):

    stock = input("Enter stock name: ").upper()

    if stock in stock_prices:

        price = stock_prices[stock]

        quantity = int(input("Enter quantity: "))

        investment = price * quantity

        print("Investment:", investment)

        total_investment += investment

    else:
        print("Stock not found.")

print("\nTotal Investment:", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Total Investment: " + str(total_investment))

print("Portfolio saved successfully.")