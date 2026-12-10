# Exercise 3.2 - Summer Temperature
# AI usage: ChatGPT helped me understand conditional statements and temperature ranges.

# Ask the user for the temperature.
temperature = int(input("Give the temperature: "))

# Print the description based on the temperature.
if 0 <= temperature <= 10:
    print("COLD")
elif 11 <= temperature <= 15:
    print("CHILLY")
elif 16 <= temperature <= 20:
    print("NORMAL TEMPERATURE")
elif 21 <= temperature <= 25:
    print("WARM")
elif 26 <= temperature <= 30:
    print("HOT")