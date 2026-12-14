# Exercise 6.8 - Safe Password Generator
# AI usage: ChatGPT helped me understand and structure the code.

import random
import string

# Ask for the password length
length = int(input("Give the password length (minimum 5): "))

# Do not accept passwords shorter than 5 characters
while length < 5:
    print("Password length must be at least 5 characters.")
    length = int(input("Give the password length (minimum 5): "))

# Create character groups
lowercase = random.choice(string.ascii_lowercase)
uppercase = random.choice(string.ascii_uppercase)
number = random.choice(string.digits)
special = random.choice("~*$#!+%@")

# Start with one character from each required group
password = [lowercase, uppercase, number, special]

# Add random characters to reach the desired length
characters = string.ascii_letters + string.digits + "~*$#!+%@"

for count in range(length - 4):
    password.append(random.choice(characters))

# Shuffle the password characters
random.shuffle(password)

# Convert the list into a string and print it
final_password = "".join(password)
print(final_password)