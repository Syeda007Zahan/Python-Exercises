# Exercise 9.4 - Numbered Participant List
# AI usage declaration:
# ChatGPT helped me understand how to convert user input into a list,
# remove extra spaces, sort names by first name and surname,
# and reuse a function to print different versions of a list.
# I learned how split(), strip(), sorted(), reversed(), join(),
# and list comprehension work together.

# Import the function from functions.py.
from exercise_set9.functions import show_numbered_list

# Ask the user to enter participant names separated by commas.
people_string = input("Write all participants, separated by a comma:\n")

# Convert the input text into a list by splitting at each comma.
people = people_string.split(",")

# Remove extra spaces from the beginning and end of each name.
people = [person.strip() for person in people]

# Display the participant list in the original order.
show_numbered_list("Original order:", people)

# Sort the participant names alphabetically by first name.
people = sorted(people)

# Display the list sorted by first name.
show_numbered_list("Alphabetic order by first name:", people)

# Change each name from Firstname Surname to Surname Firstname.
# split() separates the two names, reversed() changes their order,
# and join() combines them back into a single string.
people = [" ".join(reversed(person.split(" "))) for person in people]

# Sort the converted names alphabetically by surname.
people = sorted(people)

# Display the list sorted by surname.
show_numbered_list("Alphabetic order by last name:", people)