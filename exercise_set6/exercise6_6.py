# Exercise 6.6 - Basket: Ignore a Word
# AI usage: ChatGPT helped me understand and structure the code.

# Create the basket list
basket = ["apple", "banana", "cherry", "carrot",
          "potato", "tomato", "cabbage"]

# Ask the user which word to ignore
word = input("Which word to ignore? ")

# Check if the word exists in the list
if word in basket:
    for item in basket:
        if item == word:
            continue
        print(item)
else:
    print("Word not found.")