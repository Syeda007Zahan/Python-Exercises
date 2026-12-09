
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

coins_1 = cents // 1

print("Amount of 50 cents:", coins_50)
print("Amount of 20 cents:", coins_20)
print("Amount of 10 cents:", coins_10)
print("Amount of 5 cents:", coins_5)
print("Amount of 2 cents:", coins_2)
print("Amount of 1 cents:", coins_1)
