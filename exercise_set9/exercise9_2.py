# Exercise 9.2 - Count Seconds
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to import a function
# from another Python file and use it to calculate total seconds.
# AI explained how to call the function with three arguments
# and display the returned result.

# Import the count_seconds function from functions.py.
from exercise_set9.functions import count_seconds

# Ask the user to enter hours, minutes, and seconds.
hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))

# Call the function and store the returned result.
total_seconds = count_seconds(hours, minutes, seconds)

# Display the total number of seconds.
print("Total seconds:", total_seconds)