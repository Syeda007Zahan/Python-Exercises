# Exercise 8.5 - Create a Bar Chart
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to create a bar chart
# using Python and the Matplotlib module. AI explained how to collect
# numerical input from the user, store the values in a list,
# and use plt.bar() to visualize the data.
# AI also explained how labels and titles improve chart readability.
# I reviewed and tested the code to understand how it works.

import matplotlib.pyplot as plt

# AI explained that an empty list can store the numbers
# entered by the user.
numbers = []

# AI helped me understand how a loop can collect
# multiple numerical values from the user.
count = int(input("How many numbers do you want to enter? "))

for i in range(count):
    value = int(input(f"Enter number {i + 1}: "))
    numbers.append(value)

# AI explained that plt.bar() creates a bar chart
# using the values stored in the list.
plt.bar(range(1, count + 1), numbers)

# AI helped me understand how titles and labels
# make the chart easier to read.
plt.title("Bar Chart of User Numbers")
plt.xlabel("Number")
plt.ylabel("Value")

# AI explained that show() displays the chart window.
plt.show()