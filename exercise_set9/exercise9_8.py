
# Exercise 9.8 - Currency Exchanger
# AI helped me understand how to call a function from functions.py.
# I reviewed and tested the code.

# Import the functions module.
import functions

# Ask the user for the amount of money.
amount = float(input("Enter the amount of money: "))

# Ask for the original currency.
original_currency = input(
    "Enter the original currency (euro, dollar, pound): "
).lower()

# Ask for the target currency.
target_currency = input(
    "Enter the target currency (euro, dollar, pound): "
).lower()

# Call the function to convert the money.
result = functions.convert_money(
    amount, original_currency, target_currency
)

# Display the converted amount.
print("Converted amount:", round(result, 2), target_currency)
