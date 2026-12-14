# Exercise 8.2 - Number Guessing Game
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to create a number guessing
# game using Python. AI explained the random module, while loops,
# comparison conditions, and how to use Colorama background colors.
# AI also helped me understand how a Boolean variable can control
# when the loop stops. I reviewed and tested the code to understand
# the program's logic.

import random
from colorama import Back, Style

# AI explained that random.randint(1, 20) generates
# one random integer between 1 and 20, inclusive.
# The number is generated before the loop, as required.
guess_number = random.randint(1, 20)

# AI helped me understand that a Boolean variable can
# indicate whether the user has guessed correctly.
win = False

# AI explained that while not win keeps the loop running
# until the win variable becomes True.
while not win:
    guess = int(input("Guess the number (1-20): "))

    # AI helped me understand how to compare the user's
    # guess with the randomly generated number.
    if guess > guess_number:
        print(Back.RED + "Too high." + Style.RESET_ALL)

    elif guess < guess_number:
        print(Back.BLUE + "Too low." + Style.RESET_ALL)

    else:
        print(Back.GREEN + "CONGRATULATIONS!" + Style.RESET_ALL)

        # AI explained that setting win to True
        # makes the while loop end.
        win = True