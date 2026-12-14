# Exercise 6.2 - Multiplication Table
# AI usage: ChatGPT helped me understand and structure the code.

# Keep the application running until the user enters 0
while True:

    # Ask the user which multiplication table they want
    number = int(input("Which multiplication table would you like to see? (1-10). 0 stops program: "))

    # Stop the application if the user enters 0
    if number == 0:
        break

    # Check if the number is outside the allowed range
    elif number < 1 or number > 10:
        print("Wrong number format.")

    # Print the multiplication table if the number is valid
    else:
        for multiplier in range(1, 11):

            # Calculate and print each multiplication row
            print(f"{number} * {multiplier} = {number * multiplier}")