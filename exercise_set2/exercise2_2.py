# Exercise 2.2 - Right Triangle Hypotenuse
# AI usage: ChatGPT helped me understand the Pythagorean theorem.

import math

# Ask the user for the two legs of the triangle.
a = float(input("Give the first leg:\n"))
b = float(input("Give the second leg:\n"))

# Calculate the hypotenuse and round to two decimals.
c = math.sqrt(a ** 2 + b ** 2)
print(f"Hypotenuse: {c:.2f} m")