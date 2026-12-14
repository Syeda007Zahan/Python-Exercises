
# Exercise 4.5 - Student Special Price
# AI usage: I used ChatGPT to understand Boolean variables,
# conditional statements, and the special-price conditions.

# Create a Boolean variable with the starting value False.
# AI usage: ChatGPT helped me understand Boolean values.
special_price = False

# Ask the user whether they are a student.
# AI usage: ChatGPT helped me use input() to get the user's answer.
student = input("Are you a student? (y/n) ")

# Ask for the travel month and convert it to an integer.
# AI usage: ChatGPT helped me understand how to convert input to int.
month = int(input("Travel month? (1-12) "))

# Check if the user is a student.
# AI usage: ChatGPT helped me understand how to use if-statements.
if student == "y":
    special_price = True

# Check whether the travel month is during summer (June-August).
# AI usage: ChatGPT helped me use a range comparison for months.
if 5 < month < 9:
    special_price = False

# Print the result based on the Boolean variable.
# AI usage: ChatGPT helped me follow the output format in the PDF.
if special_price:
    print("Special price!")
else:
    print("Normal price.")
