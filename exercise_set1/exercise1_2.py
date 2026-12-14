
# Exercise 1.2 - Product Price with VAT
# AI usage: ChatGPT helped me understand how to calculate VAT,
# convert user input to float, and round the result to two decimals.

# Ask the user for the original price and convert it to float.
# AI usage: ChatGPT helped me use input() and float().
price = float(input("Give the price without VAT: "))

# Add 25.5% VAT and round the result to two decimals.
# AI usage: ChatGPT helped me with the VAT calculation and rounding.
price_with_vat = round(price * 1.255, 2)

# Print the final price.
# AI usage: ChatGPT helped me format the output.
print(f"Price with VAT: {price_with_vat:.2f} €")
