# Exercise 7.4 - Movie Collection
# AI usage: ChatGPT helped me understand and structure the code.

# Create a list containing at least 6 movie dictionaries
movies = [
    {"name": "Casablanca", "year": 1942},
    {"name": "Forrest Gump", "year": 1994},
    {"name": "Avatar", "year": 2009},
    {"name": "Titanic", "year": 1997},
    {"name": "Inception", "year": 2010},
    {"name": "Interstellar", "year": 2014}
]

# Create empty lists for new and old movies
new_movies = []
old_movies = []

# Divide the movies based on their release year
for movie in movies:
    if movie["year"] >= 2000:
        new_movies.append(movie["name"])
    else:
        old_movies.append(movie["name"])

# Print movies released in 2000 or later
print("These movies have been released in year 2000 or later:")
for movie in new_movies:
    print(movie)

# Print movies released before 2000
print("\nThese movies have been released before the year 2000:")
print(", ".join(old_movies))