stock_prices ={
    "AAPL" : 180,
    "TSLA" : 250,
    "GOOGL": 140,
    "MSFT" : 400,
    "AMZN" : 190,
}

total_investment = 0

print("+===== STOCK PORTFOLIO TRACKER =====")

number_of_stocks = int(input("How many stock do you want to enter? "))

for i in range(number_of_stocks):

    stock_name =input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
         
        investment = price * quantity

        total_investment += investment

        print("Stock:", stock_name)
        print("Price:", price)
        print("Quantity:", quantity)
        print("Investment:" ,investment)

    else:
        print("Stock not  available:",  stock_name)
        print("\n===== PORTFOLIO SUMMARY =====")
        print("Total Investment:", total_investment)

    with open("portfolio.txt", "w") as file:
            file.write("Total Investment: " + str(total_investment))
            print("portfolio saved successfully!")

            

