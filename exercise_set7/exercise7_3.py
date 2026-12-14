# Exercise 7.3 - Shopcart Receipt
# AI usage: ChatGPT helped me understand and structure the code.

# Create the shopcart list
shopcart = [
    {"name": "Beehive - lamp", "price": 999.9},
    {"name": "Malm - bed", "price": 169.9},
    {"name": "Moomin - mug set", "price": 59.9},
    {"name": "Nemo - divan", "price": 699.9},
    {"name": "Ritz - armchair", "price": 369.9}
]

# Initialize the total price
total = 0

# Print each product and calculate the total
for product in shopcart:
    print(product["name"], product["price"])
    total += product["price"]

# Print the total price rounded to two decimals
total = round(total, 2)
print(f"Total price: {total:.2f} €")

# Calculate the VAT included in the total price
vat = total * 25.5 / 125.5
print(f"VAT (25.5%): {vat:.2f} €")

# Print the farewell message
print("Please come again!")