# Exercise 7.6 - Restaurant Search
# AI usage: ChatGPT helped me understand and structure the code.

# Create the restaurant collection
restaurants = [
    {
        "name": "North Delish",
        "rating": 4.5,
        "reservations": True,
        "services": ["lunch", "dinner"],
        "price_level": 5,
        "location": "Rovaniemi"
    },
    {
        "name": "Food Galore",
        "rating": 3.8,
        "reservations": False,
        "services": ["breakfast", "lunch"],
        "price_level": 3,
        "location": "London"
    },
    {
        "name": "Snacksy Ltd",
        "rating": 3.2,
        "reservations": False,
        "services": ["lunch", "dinner", "night"],
        "price_level": 2,
        "location": "Berlin"
    },
    {
        "name": "Arctic Bites",
        "rating": 4.7,
        "reservations": True,
        "services": ["breakfast", "lunch"],
        "price_level": 4,
        "location": "Rovaniemi"
    },
    {
        "name": "Cozy Corner",
        "rating": 4.0,
        "reservations": False,
        "services": ["dinner", "night"],
        "price_level": 2,
        "location": "Helsinki"
    }
]

# Welcome message
print("Welcome to restaurant search!")

# Ask the user for search criteria
minimum_rating = float(input("Which star rating at least for the restaurant? (1-5): "))
maximum_price = int(input("What is the maximum price level you're looking for? (1-5): "))
reservation = input("Would you like to make a reservation beforehand? (y/n): ").lower()
arrival_time = int(input("In what time would you like to arrive? (0-23): "))

# Determine the service based on arrival time
if 6 <= arrival_time <= 10:
    service = "breakfast"
elif 11 <= arrival_time <= 16:
    service = "lunch"
elif 17 <= arrival_time <= 23:
    service = "dinner"
else:
    service = "night"

# Create a list for matching restaurants
matching_restaurants = []

# Check each restaurant against the user's criteria
for restaurant in restaurants:

    if restaurant["rating"] >= minimum_rating:
        if restaurant["price_level"] <= maximum_price:
            if restaurant["reservations"] == (reservation == "y"):
                if service in restaurant["services"]:
                    matching_restaurants.append(restaurant)

# Print the matching restaurants
if matching_restaurants:
    print("Matching restaurants:")
    for restaurant in matching_restaurants:
        print(restaurant["name"], "-", restaurant["location"])
else:
    print("No matching restaurants found, unfortunately!")