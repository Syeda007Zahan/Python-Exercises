# Exercise 9.3 - Magazine Serial Check
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to import and use
# a function from another Python file.
# AI explained how input() can collect a serial number from
# the user as text.
# AI also helped me understand how to pass the entered serial
# number as a parameter to the magazine_serial_check() function.
# I learned how to store the returned result in a variable
# and display it using print().


# Import the ISSN validation function from functions.py.
from exercise_set9.functions import magazine_serial_check


# Ask the user to enter an ISSN serial number.
# The input is stored as text because it contains a hyphen.
serial = input("Give an ISSN-serial: ")


# Call the function and pass the user's serial number.
# Store the result returned by the function.
result = magazine_serial_check(serial)


# Display the validation result to the user.
print(result)