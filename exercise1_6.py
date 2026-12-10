# Exercise 1.6
# AI usage: ChatGPT helped me understand how to use
# division and remainder to distribute Euro coins.

cents = int(input("How many cents? (1-100): "))

coins_50 = cents // 50
cents = cents % 50

coins_20 = cents // 20
cents = cents % 20

coins_10 = cents // 10
cents = cents % 10

coins_5 = cents // 5
cents = cents % 5

coins_2 = cents // 2
cents = cents % 2

coins_1 = cents

print(f"\nAmount of 50 cents: {coins_50}")
print(f"Amount of 20 cents: {coins_20}")
print(f"Amount of 10 cents: {coins_10}")
print(f"Amount of 5 cents: {coins_5}")
print(f"Amount of 2 cents: {coins_2}")
print(f"Amount of 1 cents: {coins_1}")