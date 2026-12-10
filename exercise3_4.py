# Exercise 3.4 - Money and Purchase Cost
# Purpose: Check if the user has enough money for a purchase.
# AI usage: ChatGPT helped me understand the task and
#           structure the conditional logic.

# Ask the user for money and purchase cost.
money = int(input("Give money: "))
cost = int(input("Purchase cost: "))

# Check if the money is enough.
while money < cost:
    print("Not enough money, give more:")
    extra = int(input())
    money = money + extra

# Calculate and display the change.
change = money - cost

print(f"Thank you. Here's the change: {change} €")