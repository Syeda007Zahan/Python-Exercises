# Exercise 5.9 - List Comprehension
# AI usage: ChatGPT helped me understand and structure the code.

# Create a list containing at least 10 imaginary names
names = [
    "Mia", "Noah", "Luca", "Anna", "Omar",
    "Lily", "Alex", "Nora", "Zack", "Ruby",
    "Iris", "Milo"
]

# Filter names that do not contain the letter s
result = [name for name in names if "s" not in name.lower()]

# Filter names that do not contain the letter e
result = [name for name in result if "e" not in name.lower()]

# Filter names that are shorter than 8 characters
result = [name for name in result if len(name) < 8]

# Filter names that contain a maximum of 2 vowels
result = [name for name in result if sum(1 for letter in name.lower() if letter in "aeiou") <= 2]

# Print the final filtered list
print(result)