# Defining the prices and variables
prices = [2, 25, 10, 4, 22, 13]
total = 0
above_ten = 0
for price in prices:
    print(price)
    total += price
    average = total / len(prices)
    if price > 10:
        above_ten += 1

# Total of all prices
print("Total of all prices is:", total)

# Average of all prices
print("Average of the numbers is:", round(average, 2))

# Prices above 10
print("Count of prices above 10 is:", above_ten) 