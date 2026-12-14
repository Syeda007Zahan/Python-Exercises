# Exercise 9.1 - Show Personal Information
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to define a function
# using the def keyword.
# AI explained that a function without parameters can perform
# an action without receiving any input values.
# AI also explained how to use print() to display information
# and how to import a function from another Python file.
# I used AI to understand the function structure and comments.

def show_personal_info():
    # Display the person's name.
    print("John Williams")

    # Display the person's city.
    print("Rovaniemi")

    # Display the person's profession.
    print("Software engineer")


# Exercise 9.2 - Count Seconds
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to create a function
# with three parameters: hours, minutes, and seconds.
# AI explained how to convert hours into seconds by multiplying
# hours by 3600.
# AI explained how to convert minutes into seconds by multiplying
# minutes by 60.
# AI also explained how to add the converted values together.
# AI helped me understand the difference between return and print.
# The return statement sends the calculated result back to the
# calling program without displaying it directly.

def count_seconds(hours, minutes, seconds):
    # Convert hours into seconds.
    hours_in_seconds = hours * 3600

    # Convert minutes into seconds.
    minutes_in_seconds = minutes * 60

    # Add hours, minutes, and seconds to calculate the total.
    total_seconds = hours_in_seconds + minutes_in_seconds + seconds

    # Return the calculated total seconds.
    return total_seconds


# Exercise 9.3 - Magazine Serial Check
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to create a function
# that checks the format of an ISSN serial number.
# AI explained how to check the length of a string, how to
# identify the position of a hyphen, and how to verify that
# the remaining characters are digits.
# I used AI to understand the validation logic and the purpose
# of returning a result instead of printing inside the function.
# I reviewed the code and tested it with valid and invalid inputs.

def magazine_serial_check(serial):
    # Check whether the serial contains exactly 9 characters.
    if len(serial) != 9:
        return "Incorrect ISSN."

    # Check whether the hyphen is located in the middle.
    if serial[4] != "-":
        return "Incorrect ISSN."

    # Remove the hyphen and check whether all other
    # characters are numeric digits.
    digits = serial[:4] + serial[5:]

    if not digits.isdigit():
        return "Incorrect ISSN."

    # Return the validation result when all checks pass.
    return "Valid ISSN."

# Exercise 9.4 - Show Numbered Participant List
# AI usage declaration:
# ChatGPT helped me understand how to use a function with two parameters,
# how to print a numbered list with enumerate(), and how sorting works.
# I learned that the same function can display different lists by
# changing the title and data arguments.

def show_numbered_list(title, data):
    # Print the title provided by the application.
    print(title)

    # Use enumerate() to number each participant.
    # start=1 makes the numbering begin from 1 instead of 0.
    for number, person in enumerate(data, start=1):
        # Print the number and the participant's name.
        print(f"{number}. {person}")


        # Exercise 9.5: Calculating the volumes of geometric objects

        # AI USAGE DECLARATION:
        # ChatGPT assisted me in understanding how to create and use functions
        # for calculating the volumes of a box, a ball, and a pipe.
        # AI explained the mathematical formulas and how to pass parameters
        # into functions.
        #
        # I used AI to help me understand the difference between defining
        # a function, calling a function, and returning a calculated result.
        #
        # I reviewed the code and tested the functions to understand
        # how they work.

import math

        # Function 1: Calculate the volume of a box.
def box_volume(length, width, height):
            volume = length * width * height
            return volume

        # Function 2: Calculate the volume of a ball.
def ball_volume(radius):
            volume = (4 / 3) * math.pi * radius ** 3
            return volume

        # Function 3: Calculate the volume of a pipe.
def pipe_volume(radius, length):
            volume = math.pi * radius ** 2 * length
            return volume


# Exercise 9.6 - Lottery Numbers
# ChatGPT helped me understand how to generate random numbers
# and avoid duplicate numbers in a list.
# I reviewed and tested the code.

# Import the random module to generate random numbers.
import random


# Function to generate seven unique lottery numbers.
def generate_lottery_numbers():

    # Create an empty list to store the lottery numbers.
    lotto_numbers = []

    # Continue generating numbers until the list contains seven numbers.
    while len(lotto_numbers) < 7:

        # Generate a random number between 1 and 40.
        number = random.randint(1, 40)

        # Check if the number is not already in the list.
        if number not in lotto_numbers:

            # Add the number to the list if it is unique.
            lotto_numbers.append(number)

    # Return the completed list of lottery numbers.
    return lotto_numbers
