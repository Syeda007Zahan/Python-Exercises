# Exercise 6.9 - Second-Hand Car Sale Price
# AI usage: ChatGPT helped me understand and structure the code.

import datetime

# Get the current year
current_year = datetime.datetime.now().year

# Repeat the application for multiple cars
while True:

    # Ask for car information
    original_price = float(input("Original price of the car: "))
    manufacturing_year = int(input("Year of manufacturing: "))
    kilometers = int(input("Driven kilometers: "))
    category = int(input("Price category (1 or 2): "))
    imported = input("Is it an import car? (y/n): ").lower()

    # Calculate the car's age
    age = current_year - manufacturing_year

    # Calculate average kilometers per year
    if age > 0:
        km_per_year = kilometers / age
    else:
        km_per_year = kilometers

    # Set depreciation rates based on category and mileage
    if category == 2:
        if km_per_year >= 30000:
            first_rate = 0.10
            later_rate = 0.07
            minimum_price = original_price * 0.12
        else:
            first_rate = 0.08
            later_rate = 0.05
            minimum_price = original_price * 0.12

    elif category == 1:
        if km_per_year >= 30000:
            first_rate = 0.07
            later_rate = 0.04
            minimum_price = original_price * 0.18
        else:
            first_rate = 0.05
            later_rate = 0.03
            minimum_price = original_price * 0.18

    else:
        print("Invalid price category.")
        continue

    # Calculate depreciation for the first five years
    price = original_price

    for year in range(min(age, 5)):
        price = price * (1 - first_rate)

    # Calculate depreciation after the first five years
    for year in range(max(age - 5, 0)):
        price = price * (1 - later_rate)

    # Do not let the price fall below the minimum
    if price < minimum_price:
        price = minimum_price

    # Add tax for imported cars
    if imported == "y":
        price = price * 1.255

    # Print the final sale price
    print(f"Final price: {price:.0f} €")

    # Ask whether the user wants to enter another car
    again = input("Do you want to insert another car? (y/n): ").lower()

    if again == "n":
        print("Thank you for using the application!")
        break