# Exercise 9.11: Sorting Complex Data
# AI helped me understand how to call the sorting function.
# I reviewed and tested the code.


# Import the functions from functions.py.
import functions


# Create a list of dictionaries containing cities and landmarks.
landmarks = [
    {"city": "Paris", "landmark": "Louvre Museum"},
    {"city": "London", "landmark": "National Gallery"},
    {"city": "Paris", "landmark": "Eiffel Tower"},
    {"city": "London", "landmark": "Madame Tussauds"},
    {"city": "London", "landmark": "British Museum"},
    {"city": "Paris", "landmark": "Notre Dame"}
]


# Call the function to sort the landmarks.
sorted_landmarks = functions.city_landmark_sort(landmarks)


# Display the sorted landmarks.
for item in sorted_landmarks:
    print(item["city"] + ": " + item["landmark"])