# Exercise 5.2 - Average Rain Amount
# AI usage: ChatGPT helped me understand and structure the loop.

total = 0

for month in range(12):
    rain_amount = int(input("Give rain amount of month: "))
    total += rain_amount

average = total / 12

print(f"Year average for rain = {average:.1f} mm")