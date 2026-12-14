# Exercise 6.7 - Find a Number Divisible by 5 and 7
# AI usage: ChatGPT helped me understand and structure the code.

# Ask the user for the range
start = int(input("Give the range start: "))
end = int(input("Give the range end: "))

# Search through the range
for number in range(start, end + 1):

    # Skip numbers that are not divisible by 5
    if number % 5 != 0:
        print(f"{number} is not divisible by 5, skip.")
        continue

    # Skip numbers that are not divisible by 7
    if number % 7 != 0:
        print(f"{number} is not divisible by 7, skip.")
        continue

    # Found a number divisible by both 5 and 7
    print(f"The number {number} is divisible by both 5 and 7!")
    print("Stopping the search.")
    break

else:
    # This runs if no suitable number is found
    print("Suitable number not found within range.")