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