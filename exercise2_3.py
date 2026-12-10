# Exercise 2.3 - Salary and Taxes
# AI usage: ChatGPT helped me understand the tax calculation
# and format the output.

# Ask for monthly salary and tax percentage.
salary = float(input("Your monthly salary:\n"))
tax_percentage = float(input("Your tax percentage:\n"))

# Calculate taxes and earnings after taxes.
taxes = salary * tax_percentage / 100
earnings = salary - taxes

# Display the results rounded to two decimals.
print(f"Earnings: {earnings:.2f} €")
print(f"Taxes: {taxes:.2f} €")