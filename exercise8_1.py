# Exercise 8.1 - Age Validation
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding and developing this program.
# AI explained how to use the datetime module to obtain the current year,
# how to store user input in a list using append(), and how to process
# the list using a second for loop.
# AI also helped me understand how to use Colorama to display text
# in green and red. I reviewed the code and tested the program
# to understand how each part works.

from datetime import datetime
from colorama import Fore, Style

# AI explained that datetime.now().year returns the current year.
# This allows the program to calculate ages dynamically.
year = datetime.now().year

# AI helped me understand that an empty list can store
# multiple birth years entered by the user.
birth_years = []

# This loop runs five times to collect the birth years.
# AI explained how range(5) controls the number of repetitions.
for i in range(5):
    birth_year = int(input(Fore.GREEN + f"Give the birth year of person {i + 1}: "))
    birth_years.append(birth_year)

# AI explained how a second loop can process each value
# stored in the birth_years list.
for birth_year in birth_years:
    # AI helped me understand that age is calculated by
    # subtracting the birth year from the current year.
    age = year - birth_year

    # AI explained how an if condition checks whether
    # the age is within the accepted range of 0 to 125.
    if 0 <= age <= 125:
        print(Fore.GREEN + f"{age} years old, age OK!")
    else:
        print(Fore.RED + f"{age} years old, incorrect age.")

# AI explained that Style.RESET_ALL resets the console
# formatting so the final message appears in normal text.
print(Style.RESET_ALL + "All done!")