# Exercise 6.1 - Find the Largest Number
# AI usage: ChatGPT helped me understand and structure the code.

# Create a variable to store the largest number
biggest = 0

# Ask the user to enter 5 positive integers
for count in range(5):

    # Ask for a number and convert it to an integer
    number = int(input("Give a positive integer: "))

    # Check if the number is larger than the current biggest number
    if number > biggest:

        # Update the biggest number
        biggest = number

# Print only the largest number
print(biggest)