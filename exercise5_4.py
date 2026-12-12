# Exercise 5.4 - City List
# AI usage: ChatGPT helped me understand and structure the loop.

cities = ["Rome", "Athens", "Stockholm", "London", "Dublin", "Paris"]

cities.sort()

row = 1

for city in cities:
    print(f"{row}: {city}")
    row += 1