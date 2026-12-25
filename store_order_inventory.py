# Homework - Manage store order and inventory

# Prices dictionary with 5 items and their prices
prices = {
    "apple": 30,
    "banana": 10,
    "milk": 50,
    "bread": 40,
    "eggs": 60,
}

# Set with 2 items that are out of stock
out_of_stock = {"milk", "eggs"}

# Order list with items to buy
order = ["apple", "milk", "bread", "eggs", "banana"]

# Keep a running total
total = 0

# Loop through the order list
for item in order:
    if item in out_of_stock:
        print(item, "- unavailable")
    else:
        item_price = prices[item]
        total = total + item_price
        print(item, "- added, price:", item_price)

# Print the final order value
print("Final order value:", total)
