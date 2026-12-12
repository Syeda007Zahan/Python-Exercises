# Exercise 5.1 - Loops
# AI usage: ChatGPT helped me understand and structure the loops.

# a) Print numbers 1-50 using a while loop
number = 1

while number <= 50:
    print(number)
    number += 1

# b) Print numbers 1-50 using a for loop
for number in range(1, 51):
    print(number)

# c) Calculate the sum of numbers 1-30
total = 0

for number in range(1, 31):
    total += number

print("Sum:", total)

# d) Print years 2005-2010 on one line
for year in range(2005, 2011):
    print(year, end=" ")