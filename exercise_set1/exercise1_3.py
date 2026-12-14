
# Exercise 1.3 - Estimated Fuel Consumption

# AI usage: ChatGPT helped me understand how to get
# an integer input from the user.
trip_length = int(input("Give the trip length: "))

# The vehicle consumes 6.5 liters per 100 kilometers.
# AI usage: ChatGPT helped me calculate the fuel consumption.
consumption = round(trip_length * 6.5 / 100, 1)

# Print the estimated consumption rounded to one decimal.
# AI usage: ChatGPT helped me format the output.
print(f"Consumption: {consumption} l")
