# Exercise 7.1 - Cafe Dictionary
# AI usage: ChatGPT helped me understand and structure the code.

# Create the cafe dictionary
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

# Print the cafe name
print(cafe["name"])

# Print the cafe address
print(cafe["location"]["address"])

# Print the postal code and city
print(cafe["location"]["zip_code"], cafe["location"]["city"])

# Print the cafe website
print(cafe["website"])

# Print the categories on one line
print("Services:", ", ".join(cafe["categories"]))