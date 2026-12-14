# Exercise 5.8 - Caesar Cipher
# AI usage: ChatGPT helped me understand and structure the code.

# Ask the user to enter text
text = input("Give text: ")

# Ask the user for the shift number
shift = int(input("Give shift number: "))

# Create an empty variable for the converted text
converted = ""

# Go through each character in the original text
for character in text:

    # Get the character's position in the character set
    index = ord(character)

    # Increase the position by the shift number
    new_index = index + shift

    # Convert the new position back into a character
    new_character = chr(new_index)

    # Add the new character to the converted text
    converted += new_character

# Print the converted text
print(converted)