# Exercise 2.7 - Quadratic Equation
# AI usage: ChatGPT helped me understand the quadratic formula.

import math

# Ask the user for the coefficients.
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

# Calculate the discriminant.
discriminant = b ** 2 - 4 * a * c

# Calculate the two different values of x.
x1 = (-b + math.sqrt(discriminant)) / (2 * a)
x2 = (-b - math.sqrt(discriminant)) / (2 * a)

# Display the results.
print(f"x1 = {x1}")
print(f"x2 = {x2}")