# Exercise 7.2 - Inventory of Nested Lists
# AI usage: ChatGPT helped me understand and structure the code.

# Create the fruits list
fruits = ["apple", "pear", "banana"]

# Create the berries list
berries = ["strawberry", "blueberry", "blackberry"]

# Create the vegetables list
vegetables = ["carrot", "kale", "cucumber"]

# Create the inventory list containing the other lists
inventory = [fruits, berries, vegetables]

# Print the contents using nested loops
for item_list in inventory:
    for item in item_list:
        print(item)