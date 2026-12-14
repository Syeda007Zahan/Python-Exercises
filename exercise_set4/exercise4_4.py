
# Exercise 4.4 - Exception Handling
# AI usage: I used ChatGPT to understand how try-except
# handles errors when converting and dividing numbers.

# Ask the user for the first number and convert it to an integer.
# AI usage: ChatGPT helped me understand input() and int().
try:
    first_number = int(input("First number: "))

    # Ask the user for the second number and convert it.
    # AI usage: ChatGPT helped me use int() for the second input.
    second_number = int(input("Second number: "))

    # Divide the first number by the second number.
    # AI usage: ChatGPT helped me understand how to handle
    # a possible division-by-zero error.
    result = first_number / second_number
    print(result)

# Handle inputs that cannot be converted into integers.
# AI usage: ChatGPT helped me understand the ValueError exception.
except ValueError:
    print("Incorrect format.")

# Handle division by zero.
# AI usage: ChatGPT helped me understand ZeroDivisionError.
except ZeroDivisionError:
    print("You can't divide by zero.")
