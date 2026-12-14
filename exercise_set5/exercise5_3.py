# Exercise 5.3 - Circle Area Calculator
# AI usage: ChatGPT helped me understand and structure the loop.

import math

answer = "y"

while answer != "n":
    radius = int(input("Give radius: "))

    area = math.pi * radius ** 2

    print(f"Circle area: {area:.2f}")

    answer = input("Do you want to continue? (y/n): ")