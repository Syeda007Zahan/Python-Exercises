money = int(input("Give money:\n"))
cost = int(input("Purchase cost:\n"))

if money >= cost:
    change = money - cost
    print(f"Thank you. Here's the change: {change} €")
else:
    more_money = int(input("Not enough money, give more:\n"))
    money = money + more_money

    if money >= cost:
        change = money - cost
        print(f"Thank you. Here's the change: {change} €")
    else:
        print("You don't have enough money.")