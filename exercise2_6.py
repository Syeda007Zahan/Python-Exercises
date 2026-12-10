
# Exercise 2.6 - Advanced Visual Puzzle
# AI usage: ChatGPT helped me understand how to represent
# the puzzle equations using Python calculations.

# Calculate the value of the cherries.
cherries = 2 + 2 * 2 + 2 - 2 - 2

# Calculate the value of the apple.
apple = (3 + 10 - 4) ** 0.5 / 3 + (5 ** 3 - 5) / 20 + 3

# Calculate the orange and banana values.
orange = apple - 9
bananas = cherries - 10

# Calculate the pear value.
pear = bananas - 8

# Calculate the final expression.
result = apple - bananas + orange * (pear + cherries)

print(f"Result = {result}")
