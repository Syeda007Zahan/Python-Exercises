# Exercise 3.1 - Bigger Number
# AI usage: ChatGPT helped me understand the if-elif-else structure.

# Ask the user for two integers.
first_number = int(input("Give first number: "))
second_number = int(input("Give second number: "))

# Compare the numbers and print the bigger one.
if first_number > second_number:
    print(f"Bigger number = {first_number}")
elif second_number > first_number:
    print(f"Bigger number = {second_number}")
else:
    print("Numbers are equal.")