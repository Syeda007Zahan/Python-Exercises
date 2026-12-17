
# Exercise 7.1 - Cafe Dictionary
#
# AI USAGE DOCUMENTATION:
# ChatGPT was used as a learning assistant to help understand the
# exercise requirements and explain the Python concepts used.
# AI provided guidance on:
# - Creating and organizing a dictionary.
# - Working with nested dictionaries and lists.
# - Accessing dictionary values using their keys.
# - Understanding how to retrieve values from an inner dictionary.
# - Using the join() method to display list elements on one line.
# - Understanding the structure and purpose of each code block.
#
# The original code was provided by the student.
# AI assistance was used for explanations and documentation,
# not to introduce additional functionality or change the program.
# The student is responsible for reviewing, understanding,
# running and verifying the final code.

# --------------------------------------------------
# 1. CREATE THE CAFE DICTIONARY
# --------------------------------------------------
# Create a dictionary named 'cafe' containing information
# about an imaginary cafe.
#
# The dictionary contains different data types:
# - Strings for the cafe name and website.
# - A list containing the cafe service categories.
# - A nested dictionary containing location information.
#
# A nested dictionary is a dictionary stored inside another
# dictionary. Its values can be accessed using multiple keys.

cafe = {
    "name": "Imaginary Cafe Ltd.",
    "website": "https://edu.frostbit.fi/sites/cafe/en",
    "categories": [
        "cafe",
        "tea",
        "lunch",
        "breakfast"
    ],
    "location": {
        "city": "Rovaniemi",
        "address": "Test address 22",
        "zip_code": "FI-96100"
    }
}

# --------------------------------------------------
# 2. PRINT THE CAFE NAME
# --------------------------------------------------
# Access the value associated with the "name" key
# in the main cafe dictionary.
# Print the cafe name on the screen.

print(cafe["name"])

# --------------------------------------------------
# 3. PRINT THE CAFE ADDRESS
# --------------------------------------------------
# The "location" key contains another dictionary.
# First, access the nested location dictionary.
# Then, use the "address" key to retrieve the address.
# Print the cafe's street address.

print(cafe["location"]["address"])

# --------------------------------------------------
# 4. PRINT THE POSTAL CODE AND CITY
# --------------------------------------------------
# Access the nested location dictionary again.
# Retrieve the postal code using the "zip_code" key.
# Retrieve the city using the "city" key.
# Both values are printed on the same line.
# The print() function separates the values with a space
# by default.

print(cafe["location"]["zip_code"], cafe["location"]["city"])

# --------------------------------------------------
# 5. PRINT THE CAFE WEBSITE
# --------------------------------------------------
# Access the "website" key in the main cafe dictionary.
# Print the website address so the user can see the
# cafe's website.

print(cafe["website"])

# --------------------------------------------------
# 6. PRINT THE CAFE SERVICES ON ONE LINE
# --------------------------------------------------
# The "categories" key contains a list of cafe services.
# The join() method combines all the list elements into
# one string, using ", " (comma and space) as a separator.
# This displays all services on a single line.
# The text "Services:" is printed before the categories.

print("Services:", ", ".join(cafe["categories"]))
