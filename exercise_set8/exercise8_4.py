# Exercise 8.4 - Prime Numbers
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to identify prime numbers
# using Python. AI explained how loops can check whether a number
# is divisible by other numbers, how the modulo operator (%) works,
# and how to use a Boolean variable to identify prime numbers.
# AI also explained how Colorama background colors can be used
# to display prime and non-prime numbers differently.
# I reviewed and tested the code to understand its logic.

from colorama import Back, Style

# AI explained that range(2, 101) checks numbers from 2 to 100.
for number in range(2, 101):

    # AI helped me understand that a number is assumed prime
    # until a divisor is found.
    is_prime = True

    # This loop checks whether the number is divisible
    # by any number between 2 and number - 1.
    # AI explained how the modulo operator (%) checks remainders.
    for divisor in range(2, number):
        if number % divisor == 0:
            is_prime = False
            break

    # AI explained how the Boolean variable controls
    # which background color is used for printing.
    if is_prime:
        print(Back.GREEN + str(number) + Style.RESET_ALL)
    else:
        print(Back.RED + str(number) + Style.RESET_ALL)