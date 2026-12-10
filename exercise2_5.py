# Exercise 2.5 - Using Random Numbers
# AI usage: ChatGPT helped me understand random number generation.

import random

# Generate a random number between 1 and 10.
random_number = random.randint(1, 10)

# Generate two random rectangle sides between 2 and 10.
side1 = random.randint(2, 10)
side2 = random.randint(2, 10)

# Calculate the rectangle area.
area = side1 * side2

# Print all values on separate lines.
print(f"Random number: {random_number}")
print(f"First random side: {side1}")
print(f"Second random side: {side2}")
print(f"Rectangle area: {area}")