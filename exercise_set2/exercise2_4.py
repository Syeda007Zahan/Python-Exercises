# Exercise 2.4 - Fuel Consumption
# AI usage: ChatGPT helped me understand the fuel consumption calculation.

# Ask for distances in kilometers.
outside_km = int(input("Kilometers outside urban area:\n"))
inside_km = int(input("Kilometers within urban area:\n"))

# Calculate fuel consumption for each area.
outside_fuel = outside_km * 5.1 / 100
inside_fuel = inside_km * 7.5 / 100

# Calculate and display total fuel consumption.
total_fuel = outside_fuel + inside_fuel
print(f"Consumption: {total_fuel:.2f} l")