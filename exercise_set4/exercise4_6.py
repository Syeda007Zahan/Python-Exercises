
# Advanced Exercise 4.6 - Temperature and Humidity
# AI usage: I used ChatGPT to understand the flowchart,
# Boolean variables, and how the conditions are connected.

# Create the required Boolean variables.
# AI usage: ChatGPT helped me understand Boolean values
# and why each variable starts as False.
freezing = False
heatwave = False
raining = False
hailstorm = False

# Ask the user for the outside temperature.
# AI usage: ChatGPT helped me use input() and convert
# the temperature into an integer.
temperature = int(input("Outside temperature: "))

# Ask the user for the humidity percentage.
# AI usage: ChatGPT helped me convert the humidity input
# into an integer value.
humidity = int(input("Humidity percentage: "))

# Change the Boolean variables according to the conditions.
# AI usage: ChatGPT helped me understand how to set Boolean
# variables based on temperature and humidity conditions.

if temperature < 0:
    freezing = True

if humidity > 80:
    if temperature < -20:
        hailstorm = True
    else:
        raining = True

if temperature > 20:
    heatwave = True

# Print the given temperature.
# AI usage: ChatGPT helped me organize the output section
# according to the exercise flowchart.
print(f"Temperature: {temperature} degrees.")

# Print the freezing message when the freezing variable is True.
# AI usage: ChatGPT helped me use a Boolean condition
# to decide whether to print the message.
if freezing:
    print("It's freezing outside.")

# Print the appropriate weather message.
# AI usage: ChatGPT helped me understand how to use
# conditional statements to handle hailstorm and rain.
if hailstorm:
    print("It's a hailstorm, be careful!")
elif raining:
    print("It's raining.")

# Print the heatwave message, unless it is raining.
# AI usage: ChatGPT helped me handle the condition where
# rain and heatwave happen at the same time.
if heatwave:
    if raining:
        print("It's damp and hot")
    else:
        print("Heatwave! Remember to hydrate!")
